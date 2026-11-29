#!/usr/bin/env python3
"""Testes unitarios para bin/indexnow.py."""

import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest import mock
import urllib.error

# Permite importar indexnow tanto a partir de bin/ quanto da raiz
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import indexnow
from indexnow import (
    ENDPOINT,
    HOST,
    LOTE,
    calcular_hash,
    descobrir_chave,
    enviar_lote,
    gerar_manifesto,
    localizacao_chave,
    submeter_urls,
    url_para_arquivo,
    urls_a_enviar,
    verificar_chave_remota,
)


class TestMapeamentoUrlArquivo(unittest.TestCase):
    """Testes de resolucao de URL do sitemap para arquivo local em site_dir."""

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.site = Path(self.temp_dir.name)

        # Cria estrutura de arquivos para teste
        (self.site / "index.html").write_text("home", encoding="utf-8")
        (self.site / "blog").mkdir(parents=True)
        (self.site / "blog" / "index.html").write_text("blog index", encoding="utf-8")
        (self.site / "portfolio").mkdir(parents=True)
        (self.site / "portfolio" / "desire-lines.html").write_text("desire lines", encoding="utf-8")
        (self.site / "2024" / "05" / "19").mkdir(parents=True)
        (self.site / "2024" / "05" / "19" / "post.html").write_text("post", encoding="utf-8")
        (self.site / "CV").mkdir(parents=True)
        (self.site / "CV" / "Profile.pdf").write_bytes(b"%PDF-1.4 sample")
        (self.site / "assets" / "download").mkdir(parents=True)
        (self.site / "assets" / "download" / "Currículo.pdf").write_bytes(b"%PDF-1.4 curriculo")

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_raiz_barra(self):
        url = f"https://{HOST}/"
        res = url_para_arquivo(url, self.site)
        self.assertIsNotNone(res)
        self.assertEqual(res, self.site / "index.html")

    def test_diretorio_com_barra(self):
        url = f"https://{HOST}/blog/"
        res = url_para_arquivo(url, self.site)
        self.assertIsNotNone(res)
        self.assertEqual(res, self.site / "blog" / "index.html")

    def test_path_sem_extensao(self):
        # Ex: portfolio/desire-lines que aponta para desire-lines.html
        url = f"https://{HOST}/portfolio/desire-lines"
        res = url_para_arquivo(url, self.site)
        self.assertIsNotNone(res)
        self.assertEqual(res, self.site / "portfolio" / "desire-lines.html")

    def test_arquivo_html(self):
        url = f"https://{HOST}/2024/05/19/post.html"
        res = url_para_arquivo(url, self.site)
        self.assertIsNotNone(res)
        self.assertEqual(res, self.site / "2024" / "05" / "19" / "post.html")

    def test_arquivo_pdf(self):
        url = f"https://{HOST}/CV/Profile.pdf"
        res = url_para_arquivo(url, self.site)
        self.assertIsNotNone(res)
        self.assertEqual(res, self.site / "CV" / "Profile.pdf")

    def test_path_com_percent_encoding(self):
        url = f"https://{HOST}/assets/download/Curr%C3%ADculo.pdf"
        res = url_para_arquivo(url, self.site)
        self.assertIsNotNone(res)
        self.assertEqual(res, self.site / "assets" / "download" / "Currículo.pdf")

    def test_url_sem_arquivo(self):
        url = f"https://{HOST}/inexistente.html"
        res = url_para_arquivo(url, self.site)
        self.assertIsNone(res)

    def test_outro_host(self):
        url = "https://outrohost.com/index.html"
        res = url_para_arquivo(url, self.site)
        self.assertIsNone(res)


class TestDiffUrlsAEnviar(unittest.TestCase):
    """Testes da funcao pura urls_a_enviar."""

    def test_sem_anterior_envia_tudo(self):
        novo = {"https://site/a": "h1", "https://site/b": "h2"}
        resultado = urls_a_enviar(novo, None)
        self.assertEqual(resultado, ["https://site/a", "https://site/b"])

    def test_igual_envia_vazio(self):
        novo = {"https://site/a": "h1", "https://site/b": "h2"}
        anterior = {"https://site/a": "h1", "https://site/b": "h2"}
        resultado = urls_a_enviar(novo, anterior)
        self.assertEqual(resultado, [])

    def test_hash_mudado_e_url_nova(self):
        novo = {
            "https://site/a": "h1_modificado",
            "https://site/b": "h2",
            "https://site/c": "h3_novo",
        }
        anterior = {
            "https://site/a": "h1_antigo",
            "https://site/b": "h2",
        }
        resultado = urls_a_enviar(novo, anterior)
        self.assertEqual(resultado, ["https://site/a", "https://site/c"])

    def test_url_removida_ignorada(self):
        novo = {"https://site/a": "h1"}
        anterior = {"https://site/a": "h1", "https://site/removida": "h_rem"}
        resultado = urls_a_enviar(novo, anterior)
        self.assertEqual(resultado, [])

    def test_todas_forca_todas(self):
        novo = {"https://site/a": "h1", "https://site/b": "h2"}
        anterior = {"https://site/a": "h1", "https://site/b": "h2"}
        resultado = urls_a_enviar(novo, anterior, todas=True)
        self.assertEqual(resultado, ["https://site/a", "https://site/b"])

    def test_suporte_estrutura_completa_manifesto(self):
        novo = {"versao": 1, "urls": {"https://site/a": "h1", "https://site/b": "h2_novo"}}
        anterior = {"versao": 1, "urls": {"https://site/a": "h1", "https://site/b": "h2_antigo"}}
        resultado = urls_a_enviar(novo, anterior)
        self.assertEqual(resultado, ["https://site/b"])


class TestDescobertaChave(unittest.TestCase):
    """Testes de descoberta da chave IndexNow em site_dir."""

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.site = Path(self.temp_dir.name)
        self.chave_valida = "0123456789abcdef0123456789abcdef"

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_chave_uma_valida(self):
        arq = self.site / f"{self.chave_valida}.txt"
        arq.write_text(f"{self.chave_valida}\n", encoding="utf-8")
        chave = descobrir_chave(self.site)
        self.assertEqual(chave, self.chave_valida)

    def test_chave_zero(self):
        with self.assertRaises(ValueError) as ctx:
            descobrir_chave(self.site)
        self.assertIn("Nenhuma chave", str(ctx.exception))

    def test_chave_duas(self):
        chave2 = "fedcba9876543210fedcba9876543210"
        (self.site / f"{self.chave_valida}.txt").write_text(self.chave_valida, encoding="utf-8")
        (self.site / f"{chave2}.txt").write_text(chave2, encoding="utf-8")
        with self.assertRaises(ValueError) as ctx:
            descobrir_chave(self.site)
        self.assertIn("Mais de uma chave", str(ctx.exception))

    def test_chave_conteudo_divergente(self):
        arq = self.site / f"{self.chave_valida}.txt"
        arq.write_text("conteudo_completamente_diferente", encoding="utf-8")
        with self.assertRaises(ValueError) as ctx:
            descobrir_chave(self.site)
        self.assertIn("diverge do nome", str(ctx.exception))


class TestManifesto(unittest.TestCase):
    """Testes de geracao de manifesto."""

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.site = Path(self.temp_dir.name)

        # Arquivos
        (self.site / "index.html").write_text("<html>Home</html>", encoding="utf-8")
        (self.site / "sobre.html").write_text("<html>Sobre</html>", encoding="utf-8")

        # sitemap.xml
        sitemap_xml = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
<url><loc>https://{HOST}/</loc></url>
<url><loc>https://{HOST}/sobre.html</loc></url>
<url><loc>https://{HOST}/</loc></url> <!-- duplicata intencional -->
<url><loc>https://outrohost.com/fora.html</loc></url> <!-- outro host -->
</urlset>
"""
        (self.site / "sitemap.xml").write_text(sitemap_xml, encoding="utf-8")

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_gerar_manifesto(self):
        manifesto = gerar_manifesto(self.site)
        self.assertEqual(manifesto["versao"], 1)
        urls = manifesto["urls"]
        self.assertEqual(len(urls), 2)
        self.assertIn(f"https://{HOST}/", urls)
        self.assertIn(f"https://{HOST}/sobre.html", urls)

        hash_home = hashlib.sha256(b"<html>Home</html>").hexdigest()
        self.assertEqual(urls[f"https://{HOST}/"], hash_home)


class TestSubmit(unittest.TestCase):
    """Testes de submissao ao IndexNow e do subcomando submit."""

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.site = Path(self.temp_dir.name)
        self.chave = "0123456789abcdef0123456789abcdef"
        (self.site / f"{self.chave}.txt").write_text(f"{self.chave}\n", encoding="utf-8")

        self.manifest_file = self.site / "manifest.json"
        self.previous_file = self.site / "previous.json"

        # Guarda referencias originais
        self.orig_enviar_lote = indexnow.enviar_lote
        self.orig_verificar_chave = indexnow.verificar_chave_remota

        # Mock padrao para verificacao remota (sem rede)
        indexnow.verificar_chave_remota = lambda *a, **kw: True

    def tearDown(self):
        indexnow.enviar_lote = self.orig_enviar_lote
        indexnow.verificar_chave_remota = self.orig_verificar_chave
        self.temp_dir.cleanup()

    def test_lote_10001_gera_dois_lotes(self):
        chamadas = []

        def mock_enviar(payload):
            chamadas.append(payload)
            return 200

        indexnow.enviar_lote = mock_enviar

        urls = [f"https://{HOST}/p/{i}" for i in range(10001)]
        manifesto = {"versao": 1, "urls": {u: f"hash_{i}" for i, u in enumerate(urls)}}
        self.manifest_file.write_text(json.dumps(manifesto), encoding="utf-8")

        res = indexnow.main([
            "submit",
            "--site", str(self.site),
            "--manifest", str(self.manifest_file),
        ])
        self.assertEqual(res, 0)
        self.assertEqual(len(chamadas), 2)
        self.assertEqual(len(chamadas[0]["urlList"]), 10000)
        self.assertEqual(len(chamadas[1]["urlList"]), 1)
        self.assertEqual(chamadas[0]["host"], HOST)
        self.assertEqual(chamadas[0]["key"], self.chave)
        self.assertEqual(chamadas[0]["keyLocation"], f"https://{HOST}/{self.chave}.txt")

    def test_submeter_all(self):
        chamadas = []

        def mock_enviar(payload):
            chamadas.append(payload)
            return 200

        indexnow.enviar_lote = mock_enviar

        urls = {f"https://{HOST}/p/1": "h1", f"https://{HOST}/p/2": "h2"}
        manifesto = {"versao": 1, "urls": urls}
        self.manifest_file.write_text(json.dumps(manifesto), encoding="utf-8")
        self.previous_file.write_text(json.dumps(manifesto), encoding="utf-8")

        # Sem --all e com anterior igual: nada a enviar, enviar_lote nao chamado
        res_sem_all = indexnow.main([
            "submit",
            "--site", str(self.site),
            "--manifest", str(self.manifest_file),
            "--previous", str(self.previous_file),
        ])
        self.assertEqual(res_sem_all, 0)
        self.assertEqual(len(chamadas), 0)

        # Com --all: envia todas as URLs mesmo com anterior identico
        res_com_all = indexnow.main([
            "submit",
            "--site", str(self.site),
            "--manifest", str(self.manifest_file),
            "--previous", str(self.previous_file),
            "--all",
        ])
        self.assertEqual(res_com_all, 0)
        self.assertEqual(len(chamadas), 1)
        self.assertEqual(sorted(chamadas[0]["urlList"]), sorted(urls.keys()))

    def test_status_200_retorna_0(self):
        indexnow.enviar_lote = lambda payload: 200
        manifesto = {"versao": 1, "urls": {f"https://{HOST}/p/1": "h1"}}
        self.manifest_file.write_text(json.dumps(manifesto), encoding="utf-8")

        res = indexnow.main([
            "submit",
            "--site", str(self.site),
            "--manifest", str(self.manifest_file),
        ])
        self.assertEqual(res, 0)

    def test_status_202_retorna_0(self):
        indexnow.enviar_lote = lambda payload: 202
        manifesto = {"versao": 1, "urls": {f"https://{HOST}/p/1": "h1"}}
        self.manifest_file.write_text(json.dumps(manifesto), encoding="utf-8")

        res = indexnow.main([
            "submit",
            "--site", str(self.site),
            "--manifest", str(self.manifest_file),
        ])
        self.assertEqual(res, 0)

    def test_status_403_retorna_1(self):
        indexnow.enviar_lote = lambda payload: 403
        manifesto = {"versao": 1, "urls": {f"https://{HOST}/p/1": "h1"}}
        self.manifest_file.write_text(json.dumps(manifesto), encoding="utf-8")

        res = indexnow.main([
            "submit",
            "--site", str(self.site),
            "--manifest", str(self.manifest_file),
        ])
        self.assertEqual(res, 1)

    def test_status_422_retorna_1(self):
        indexnow.enviar_lote = lambda payload: 422
        manifesto = {"versao": 1, "urls": {f"https://{HOST}/p/1": "h1"}}
        self.manifest_file.write_text(json.dumps(manifesto), encoding="utf-8")

        res = indexnow.main([
            "submit",
            "--site", str(self.site),
            "--manifest", str(self.manifest_file),
        ])
        self.assertEqual(res, 1)

    def test_status_429_retorna_1(self):
        indexnow.enviar_lote = lambda payload: 429
        manifesto = {"versao": 1, "urls": {f"https://{HOST}/p/1": "h1"}}
        self.manifest_file.write_text(json.dumps(manifesto), encoding="utf-8")

        res = indexnow.main([
            "submit",
            "--site", str(self.site),
            "--manifest", str(self.manifest_file),
        ])
        self.assertEqual(res, 1)

    def test_erro_rede_retorna_1(self):
        def mock_rede(payload):
            raise urllib.error.URLError("falha de conexao simulada")

        indexnow.enviar_lote = mock_rede
        manifesto = {"versao": 1, "urls": {f"https://{HOST}/p/1": "h1"}}
        self.manifest_file.write_text(json.dumps(manifesto), encoding="utf-8")

        res = indexnow.main([
            "submit",
            "--site", str(self.site),
            "--manifest", str(self.manifest_file),
        ])
        self.assertEqual(res, 1)

    def test_dry_run_sem_rede(self):
        chamadas_enviar = []
        chamadas_verificar = []

        def mock_enviar(payload):
            chamadas_enviar.append(payload)
            return 200

        def mock_verificar(*a, **kw):
            chamadas_verificar.append(a)
            return True

        indexnow.enviar_lote = mock_enviar
        indexnow.verificar_chave_remota = mock_verificar

        manifesto = {"versao": 1, "urls": {f"https://{HOST}/p/1": "h1"}}
        self.manifest_file.write_text(json.dumps(manifesto), encoding="utf-8")

        res = indexnow.main([
            "submit",
            "--site", str(self.site),
            "--manifest", str(self.manifest_file),
            "--dry-run",
        ])
        self.assertEqual(res, 0)
        self.assertEqual(len(chamadas_enviar), 0)
        self.assertEqual(len(chamadas_verificar), 0)

    def test_falha_verificacao_chave_remota_retorna_1(self):
        indexnow.verificar_chave_remota = lambda *a, **kw: False
        manifesto = {"versao": 1, "urls": {f"https://{HOST}/p/1": "h1"}}
        self.manifest_file.write_text(json.dumps(manifesto), encoding="utf-8")

        res = indexnow.main([
            "submit",
            "--site", str(self.site),
            "--manifest", str(self.manifest_file),
        ])
        self.assertEqual(res, 1)

    def test_erro_dados_manifesto_ausente(self):
        res = indexnow.main([
            "submit",
            "--site", str(self.site),
            "--manifest", str(self.site / "inexistente.json"),
        ])
        self.assertEqual(res, 2)

    def test_erro_dados_site_sem_chave(self):
        dir_sem_chave = self.site / "vazio"
        dir_sem_chave.mkdir()
        manifesto = {"versao": 1, "urls": {f"https://{HOST}/p/1": "h1"}}
        self.manifest_file.write_text(json.dumps(manifesto), encoding="utf-8")

        res = indexnow.main([
            "submit",
            "--site", str(dir_sem_chave),
            "--manifest", str(self.manifest_file),
        ])
        self.assertEqual(res, 2)


class TestVerificarChaveRemota(unittest.TestCase):
    """Testes unitarios para a funcao verificar_chave_remota."""

    @mock.patch("urllib.request.urlopen")
    def test_chave_correta_primeira_tentativa(self, mock_urlopen):
        mock_resp = mock.MagicMock()
        mock_resp.status = 200
        mock_resp.read.return_value = b"minhachave1234567890123456789012\n"
        mock_urlopen.return_value.__enter__.return_value = mock_resp

        ok = verificar_chave_remota(
            "minhachave1234567890123456789012",
            "https://host/chave.txt",
            tentativas=3,
            intervalo=0.0,
        )
        self.assertTrue(ok)
        self.assertEqual(mock_urlopen.call_count, 1)

    @mock.patch("urllib.request.urlopen")
    def test_chave_divergente_esgota_tentativas(self, mock_urlopen):
        mock_resp = mock.MagicMock()
        mock_resp.status = 200
        mock_resp.read.return_value = b"outrachave\n"
        mock_urlopen.return_value.__enter__.return_value = mock_resp

        ok = verificar_chave_remota(
            "minhachave1234567890123456789012",
            "https://host/chave.txt",
            tentativas=3,
            intervalo=0.0,
        )
        self.assertFalse(ok)
        self.assertEqual(mock_urlopen.call_count, 3)

    @mock.patch("urllib.request.urlopen")
    def test_sucesso_na_segunda_tentativa(self, mock_urlopen):
        mock_resp_ok = mock.MagicMock()
        mock_resp_ok.status = 200
        mock_resp_ok.read.return_value = b"minhachave"

        erro = urllib.error.HTTPError("url", 404, "Not Found", None, None)
        mock_urlopen.side_effect = [
            erro,
            mock.MagicMock(__enter__=mock.MagicMock(return_value=mock_resp_ok)),
        ]

        ok = verificar_chave_remota(
            "minhachave",
            "https://host/chave.txt",
            tentativas=3,
            intervalo=0.0,
        )
        self.assertTrue(ok)
        self.assertEqual(mock_urlopen.call_count, 2)


if __name__ == "__main__":
    unittest.main()
