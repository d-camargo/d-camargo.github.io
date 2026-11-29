#!/usr/bin/env python3
"""IndexNow: geracao de manifesto e submissao de URLs para motores de busca.

Notifica motores compativeis com o protocolo IndexNow (Bing, Yandex, Naver,
Seznam) sobre URLs criadas ou alteradas no site.
"""

import argparse
import hashlib
import json
from pathlib import Path
import re
import sys
import time
from typing import Any
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

HOST = "www.dcamargo.com.br"
ENDPOINT = "https://api.indexnow.org/indexnow"
LOTE = 10000

RE_CHAVE = re.compile(r"^[0-9a-f]{32}\.txt$")

# Tupla de regras de normalizacao aplicadas ao conteudo antes do calculo do hash.
# Mantida vazia: medicao em 2026-11-29 comprovou que o build do Jekyll neste
# projeto e 100% deterministico (sha256 identicos nos 159 .html de _site em builds
# consecutivos e em relacao a build anterior). Nenhum template usa site.time nem
# jekyll.environment; o generator e versao fixa do Jekyll; dateModified do
# jekyll-seo-tag vem da data do post. Caso um template futuro passe a injetar
# conteudo variavel, trate aqui com pares de (re.Pattern, str).
NORMALIZA: tuple[tuple[re.Pattern[str], str], ...] = ()


def descobrir_chave(site_dir: Path | str) -> str:
    """Descobre a chave IndexNow em site_dir.

    Procura arquivos com nome ^[0-9a-f]{32}\\.txt$. Exige exatamente um arquivo
    e que seu conteudo (strip) seja igual ao nome (sem .txt).
    """
    site_path = Path(site_dir)
    if not site_path.is_dir():
        raise ValueError(f"Diretorio inexistente: {site_path}")

    candidatos = [
        p for p in site_path.iterdir()
        if p.is_file() and RE_CHAVE.match(p.name)
    ]
    if not candidatos:
        raise ValueError(
            f"Nenhuma chave IndexNow encontrada em {site_path} "
            "(esperado arquivo com 32 caracteres hexadecimais .txt)"
        )
    if len(candidatos) > 1:
        nomes = sorted(p.name for p in candidatos)
        raise ValueError(
            f"Mais de uma chave IndexNow encontrada em {site_path}: {nomes}"
        )

    chave_file = candidatos[0]
    nome_esperado = chave_file.stem
    conteudo = chave_file.read_text(encoding="utf-8").strip()
    if conteudo != nome_esperado:
        raise ValueError(
            f"Conteudo de {chave_file.name} diverge do nome: "
            f"esperado '{nome_esperado}', obtido '{conteudo}'"
        )
    return conteudo


def localizacao_chave(chave: str, host: str = HOST) -> str:
    """Retorna a URL publica onde a chave IndexNow pode ser verificada."""
    return f"https://{host}/{chave}.txt"


def calcular_hash(caminho: Path) -> str:
    """Calcula o hash sha256 de um arquivo em disco, aplicando NORMALIZA se definido."""
    conteudo = caminho.read_bytes()
    if NORMALIZA:
        try:
            texto = conteudo.decode("utf-8")
            for padrao, sub in NORMALIZA:
                texto = padrao.sub(sub, texto)
            conteudo = texto.encode("utf-8")
        except UnicodeDecodeError:
            pass
    return hashlib.sha256(conteudo).hexdigest()


def url_para_arquivo(url: str, site_dir: Path | str, host: str = HOST) -> Path | None:
    """Mapeia uma URL do sitemap para o arquivo correspondente em site_dir.

    Regras:
    - Host deve coincidir com `host` (aviso e None se for outro host).
    - Path decodificado com unquote.
    - Termina em `/` -> `index.html`.
    - Se o arquivo nao existe e o path nao tem extensao -> tentar `path + ".html"`.
    - Se nao encontrado -> aviso em stderr e retorna None.
    """
    parsed = urllib.parse.urlsplit(url)
    if parsed.netloc != host:
        sys.stderr.write(f"aviso: host ignorado: {url}\n")
        return None

    path = urllib.parse.unquote(parsed.path)
    rel = path.lstrip("/")

    site_path = Path(site_dir)
    if path.endswith("/"):
        candidato = site_path / rel / "index.html" if rel else site_path / "index.html"
    else:
        candidato = site_path / rel
        if not candidato.is_file() and not Path(rel).suffix:
            candidato = site_path / f"{rel}.html"

    if not candidato.is_file():
        sys.stderr.write(f"aviso: arquivo ausente para URL: {url}\n")
        return None

    return candidato


def urls_a_enviar(
    novo: dict[str, Any],
    anterior: dict[str, Any] | None,
    todas: bool = False,
) -> list[str]:
    """Calcula a lista de URLs que devem ser enviadas ao IndexNow (funcao pura).

    - novo: manifesto ou dicionario de URLs atuais {url: sha256}.
    - anterior: manifesto ou dicionario de URLs anteriores, ou None se nao existir.
    - todas: se True (--all), retorna todas as URLs de novo.
    - Sem anterior -> todas as URLs do novo.
    - Com anterior -> apenas URLs novas ou com hash alterado. URLs removidas sao ignoradas.
    """
    novo_urls: dict[str, str] = novo.get("urls", novo) if isinstance(novo, dict) else {}
    if todas or anterior is None:
        return sorted(novo_urls.keys())

    ant_urls: dict[str, str] = anterior.get("urls", anterior) if isinstance(anterior, dict) else {}
    resultado = [
        url
        for url, sha in novo_urls.items()
        if url not in ant_urls or ant_urls[url] != sha
    ]
    return sorted(resultado)


def ler_urls_sitemap(sitemap_path: Path) -> list[str]:
    """Extrai a lista de URLs de um arquivo sitemap.xml."""
    if not sitemap_path.is_file():
        raise FileNotFoundError(f"Sitemap nao encontrado: {sitemap_path}")
    tree = ET.parse(sitemap_path)
    root = tree.getroot()
    ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    loc_elements = root.findall(".//sm:loc", ns)
    if not loc_elements:
        loc_elements = root.findall(".//loc")

    urls: list[str] = []
    for elem in loc_elements:
        if elem.text:
            url = elem.text.strip()
            if url:
                urls.append(url)
    return urls


def gerar_manifesto(site_dir: Path | str, host: str = HOST) -> dict[str, Any]:
    """Gera o dicionario do manifesto a partir do sitemap.xml e arquivos em site_dir."""
    site_path = Path(site_dir)
    sitemap_file = site_path / "sitemap.xml"
    urls = ler_urls_sitemap(sitemap_file)

    # Deduplicar preservando ordenacao
    urls_unicas = sorted(set(urls))

    urls_hashes: dict[str, str] = {}
    for url in urls_unicas:
        arquivo = url_para_arquivo(url, site_path, host=host)
        if arquivo is None:
            continue
        urls_hashes[url] = calcular_hash(arquivo)

    return {
        "versao": 1,
        "urls": urls_hashes,
    }


def verificar_chave_remota(
    chave: str,
    key_location: str,
    tentativas: int = 6,
    intervalo: float = 10.0,
) -> bool:
    """Verifica via GET se a chave publica esta acessivel e correta em key_location.

    Efetua ate `tentativas` tentativas com `intervalo` segundos entre elas.
    Retorna True assim que o corpo coincidir com a chave, ou False se esgotar.
    """
    req = urllib.request.Request(
        key_location,
        headers={"User-Agent": "IndexNow-KeyCheck/1.0"},
    )
    for tentativa in range(1, tentativas + 1):
        try:
            with urllib.request.urlopen(req, timeout=10) as resp:
                status = getattr(resp, "status", getattr(resp, "code", 200))
                if status == 200:
                    corpo = resp.read().decode("utf-8", errors="replace").strip()
                    if corpo == chave:
                        return True
                    sys.stderr.write(
                        f"aviso: chave remota em {key_location} diverge (tentativa {tentativa}/{tentativas})\n"
                    )
                else:
                    sys.stderr.write(
                        f"aviso: status {status} em {key_location} (tentativa {tentativa}/{tentativas})\n"
                    )
        except Exception as err:
            sys.stderr.write(
                f"aviso: erro ao verificar {key_location}: {err} (tentativa {tentativa}/{tentativas})\n"
            )

        if tentativa < tentativas and intervalo > 0:
            time.sleep(intervalo)

    return False


def enviar_lote(payload: dict[str, Any], endpoint: str = ENDPOINT) -> int:
    """Envia um lote de URLs ao endpoint IndexNow via POST HTTP.

    Retorna o status code HTTP (ex: 200, 202).
    Lanca urllib.error.URLError ou similar em erro de rede.
    """
    corpo_bytes = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        endpoint,
        data=corpo_bytes,
        headers={"Content-Type": "application/json; charset=utf-8"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            corpo = resp.read().decode("utf-8", errors="replace")
            sys.stdout.write(f"IndexNow status {resp.status}: {corpo}\n")
            return resp.status
    except urllib.error.HTTPError as err:
        corpo = err.read().decode("utf-8", errors="replace")
        sys.stderr.write(f"IndexNow HTTP erro [{err.code}]: {corpo}\n")
        return err.code


def submeter_urls(
    urls: list[str],
    chave: str,
    host: str = HOST,
    endpoint: str = ENDPOINT,
    lote_tamanho: int = LOTE,
) -> int:
    """Envia lista de URLs ao IndexNow dividida em lotes de ate `lote_tamanho`.

    Loga o status de cada lote. Retorna 0 se todos os lotes responderem com
    status 200 ou 202; retorna 1 em caso de status de erro ou falha de rede.
    """
    key_loc = localizacao_chave(chave, host=host)
    total_lotes = (len(urls) + lote_tamanho - 1) // lote_tamanho if urls else 0
    for idx in range(total_lotes):
        inicio = idx * lote_tamanho
        fim = inicio + lote_tamanho
        lote = urls[inicio:fim]
        payload = {
            "host": host,
            "key": chave,
            "keyLocation": key_loc,
            "urlList": lote,
        }
        try:
            status = enviar_lote(payload)
        except Exception as err:
            sys.stderr.write(
                f"IndexNow erro de rede no lote {idx + 1}/{total_lotes}: {err}\n"
            )
            return 1

        if status not in (200, 202):
            sys.stderr.write(
                f"IndexNow erro no lote {idx + 1}/{total_lotes}: status {status}\n"
            )
            return 1

        sys.stdout.write(
            f"Lote {idx + 1}/{total_lotes} ({len(lote)} URLs): status {status}\n"
        )

    return 0


def subcomando_submit(args: argparse.Namespace) -> int:
    """Executa o subcomando submit."""
    # 1. Descoberta da chave
    try:
        chave = descobrir_chave(args.site)
    except ValueError as err:
        sys.stderr.write(f"erro de dados: {err}\n")
        return 2

    # 2. Leitura do manifesto atual
    manifest_path = Path(args.manifest)
    if not manifest_path.is_file():
        sys.stderr.write(f"erro de dados: manifesto nao encontrado: {manifest_path}\n")
        return 2
    try:
        novo = json.loads(manifest_path.read_text(encoding="utf-8"))
        if not isinstance(novo, dict):
            sys.stderr.write(f"erro de dados: manifesto deve ser um objeto JSON\n")
            return 2
    except Exception as err:
        sys.stderr.write(f"erro de dados: manifesto invalido ({manifest_path}): {err}\n")
        return 2

    # 3. Leitura do manifesto anterior (se fornecido)
    anterior: dict[str, Any] | None = None
    if args.previous:
        prev_path = Path(args.previous)
        if prev_path.is_file():
            try:
                prev_data = json.loads(prev_path.read_text(encoding="utf-8"))
                if isinstance(prev_data, dict):
                    anterior = prev_data
                else:
                    sys.stderr.write(
                        f"aviso: manifesto anterior ({prev_path}) nao e um objeto JSON valido, enviando todas\n"
                    )
            except Exception as err:
                sys.stderr.write(
                    f"aviso: nao foi possivel ler manifesto anterior ({prev_path}): {err}, enviando todas\n"
                )
        else:
            sys.stderr.write(
                f"aviso: manifesto anterior nao encontrado ({prev_path}), enviando todas\n"
            )

    # 4. URLs a enviar
    urls = urls_a_enviar(novo, anterior, todas=args.all)
    if not urls:
        print("nada a enviar")
        return 0

    # 5. Contagens
    novo_urls = novo.get("urls", novo) if isinstance(novo, dict) else {}
    if not isinstance(novo_urls, dict):
        novo_urls = {}
    ant_urls = anterior.get("urls", anterior) if isinstance(anterior, dict) else {}
    if not isinstance(ant_urls, dict):
        ant_urls = {}

    novas = sum(1 for u in novo_urls if u not in ant_urls)
    alteradas = sum(1 for u, h in novo_urls.items() if u in ant_urls and ant_urls[u] != h)
    iguais = sum(1 for u, h in novo_urls.items() if u in ant_urls and ant_urls[u] == h)

    # 6. Modo --dry-run: nao faz requisicoes de rede, lista contagens e URLs
    if args.dry_run:
        print(f"URLs a enviar: {len(urls)} (novas: {novas}, alteradas: {alteradas}, iguais: {iguais})")
        for u in urls:
            print(u)
        return 0

    # 7. Verificacao da chave remota
    key_loc = localizacao_chave(chave)
    if not verificar_chave_remota(chave, key_loc):
        sys.stderr.write(f"erro: chave IndexNow nao confirmada em {key_loc}\n")
        return 1

    # 8. Envio em lotes
    print(f"Submetendo {len(urls)} URLs ao IndexNow (novas: {novas}, alteradas: {alteradas}, iguais: {iguais})...")
    return submeter_urls(urls, chave)


def subcomando_manifest(args: argparse.Namespace) -> int:
    """Executa o subcomando manifest."""
    site_dir = Path(args.site)
    out_path = Path(args.out)
    try:
        manifesto = gerar_manifesto(site_dir)
    except (FileNotFoundError, ValueError) as err:
        sys.stderr.write(f"erro de dados: {err}\n")
        return 2

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(manifesto, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return 0


def main(argv: list[str] | None = None) -> int:
    """Ponto de entrada da CLI."""
    parser = argparse.ArgumentParser(
        description="IndexNow: geracao de manifesto e submissao de URLs."
    )
    subparsers = parser.add_subparsers(dest="subcomando", required=True)

    # Subcomando manifest
    parser_manifest = subparsers.add_parser(
        "manifest",
        help="Gera o manifesto URL -> sha256 a partir de sitemap.xml e arquivos em _site.",
    )
    parser_manifest.add_argument(
        "--site",
        default="_site",
        help="Diretorio do site gerado (padrao: _site).",
    )
    parser_manifest.add_argument(
        "--out",
        required=True,
        help="Caminho do arquivo JSON de saida.",
    )

    # Subcomando submit
    parser_submit = subparsers.add_parser(
        "submit",
        help="Submete URLs ao IndexNow a partir do manifesto.",
    )
    parser_submit.add_argument(
        "--manifest",
        required=True,
        help="Caminho do arquivo JSON do manifesto atual.",
    )
    parser_submit.add_argument(
        "--previous",
        default=None,
        help="Caminho do arquivo JSON do manifesto anterior.",
    )
    parser_submit.add_argument(
        "--site",
        default="_site",
        help="Diretorio do site para descoberta da chave (padrao: _site).",
    )
    parser_submit.add_argument(
        "--all",
        action="store_true",
        help="Forca o envio de todas as URLs do manifesto.",
    )
    parser_submit.add_argument(
        "--dry-run",
        action="store_true",
        help="Simula o envio sem efetuar requisicoes de rede.",
    )

    args = parser.parse_args(argv)
    if args.subcomando == "manifest":
        return subcomando_manifest(args)
    if args.subcomando == "submit":
        return subcomando_submit(args)

    return 0


if __name__ == "__main__":
    sys.exit(main())
