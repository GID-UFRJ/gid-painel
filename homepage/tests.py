from django.test import TestCase
from django.urls import reverse


class CartilhasTests(TestCase):
    def test_pagina_de_cartilhas_carrega(self):
        resposta = self.client.get(reverse('homepage:cartilhas'))
        self.assertEqual(resposta.status_code, 200)
        self.assertContains(resposta, 'Cartilhas do GID')

    def test_pagina_inicial_aponta_para_cartilhas(self):
        resposta = self.client.get(reverse('homepage:index'))
        self.assertContains(resposta, reverse('homepage:cartilhas'))


class IdiomasTests(TestCase):
    """Versão em português (padrão, sem prefixo) e em inglês (prefixo /en/)."""

    def test_portugues_e_o_padrao(self):
        resposta = self.client.get('/cartilhas')
        self.assertEqual(resposta.status_code, 200)
        self.assertContains(resposta, '<html lang="pt-br">')
        self.assertContains(resposta, 'Cartilhas do GID')

    def test_navegador_em_ingles_continua_vendo_portugues(self):
        resposta = self.client.get('/cartilhas', HTTP_ACCEPT_LANGUAGE='en')
        self.assertContains(resposta, '<html lang="pt-br">')

    def test_versao_em_ingles(self):
        resposta = self.client.get('/en/cartilhas')
        self.assertEqual(resposta.status_code, 200)
        self.assertContains(resposta, '<html lang="en">')
        self.assertContains(resposta, 'GID Booklets')
        self.assertContains(resposta, 'available in Portuguese only')

    def test_links_internos_mantem_o_idioma(self):
        resposta = self.client.get('/en/')
        self.assertEqual(resposta.status_code, 200)
        self.assertContains(resposta, 'href="/en/cartilhas"')

    def test_seletor_de_idioma(self):
        resposta = self.client.get('/en/cartilhas')
        self.assertContains(resposta, 'href="/cartilhas"')
        resposta = self.client.get('/cartilhas')
        self.assertContains(resposta, 'href="/en/cartilhas"')

    def test_breadcrumb_em_ingles(self):
        resposta = self.client.get('/en/cartilhas')
        self.assertContains(resposta, 'Home')
        self.assertNotContains(resposta, 'Início')
