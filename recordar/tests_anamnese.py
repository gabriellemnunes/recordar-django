from django.test import TestCase, Client
from django.urls import reverse
from .models import Paciente, Anamnese

class AnamneseTests(TestCase):
    def setUp(self):
        self.p = Paciente.objects.create(nome='Maria', email='maria@example.com')
        self.url = reverse('anamnese')
        self.dados = dict(paciente=self.p.pk, queixa_principal='Dor de cabeça', sintomas='Cansaço', alergias='Nenhuma', condicoes_saude='Rinite', medicamentos_em_uso='Nenhum')

    def test_formulario(self):
        self.assertContains(self.client.get(self.url), 'Queixa principal')
        self.assertFalse(Anamnese.objects.exists())

    def test_cadastro_consulta(self):
        r = self.client.post(self.url, self.dados, follow=True)
        self.assertContains(r, 'Anamnese cadastrada com sucesso')
        self.assertContains(r, 'Dor de cabeça')
        self.assertEqual(Anamnese.objects.get(paciente=self.p).condicoes_saude, 'Rinite')

    def test_atualizacao(self):
        self.client.post(self.url, self.dados)
        self.assertContains(self.client.get(self.url, {'paciente': self.p.pk, 'editar': 1}), 'Cansaço')
        r = self.client.post(self.url, dict(self.dados, sintomas='Tontura'), follow=True)
        self.assertContains(r, 'Anamnese atualizada com sucesso')
        self.assertContains(r, 'Tontura')
        self.assertEqual(Anamnese.objects.count(), 1)
        self.assertEqual(Anamnese.objects.get().sintomas, 'Tontura')

    def test_pacientes_separados(self):
        self.client.post(self.url, self.dados)
        outro = Paciente.objects.create(nome='Outro', email='outro@example.com')
        self.assertNotContains(self.client.get(self.url, {'paciente': outro.pk}), 'Dor de cabeça')
        self.client.post(self.url, dict(self.dados, paciente=outro.pk, sintomas='Febre'))
        self.assertEqual(Anamnese.objects.get(paciente=self.p).sintomas, 'Cansaço')
        self.assertEqual(Anamnese.objects.count(), 2)

    def test_paciente_invalido(self):
        self.assertEqual(self.client.post(self.url, dict(self.dados, paciente='9999')).status_code, 404)
        self.assertFalse(Anamnese.objects.exists())

    def test_sem_pacientes(self):
        self.p.delete()
        self.assertContains(self.client.get(self.url), 'Nenhum paciente cadastrado')

    def test_csrf(self):
        self.assertEqual(Client(enforce_csrf_checks=True).post(self.url, self.dados).status_code, 403)
