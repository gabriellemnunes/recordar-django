from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from django.views.decorators.http import require_http_methods
from .models import Paciente, Anamnese
from .forms_anamnese import AnamneseForm

@require_http_methods(['GET', 'POST'])
def anamnese(request):
    pacientes = Paciente.objects.order_by('nome')
    if request.method == 'POST':
        identificador = request.POST.get('paciente', '')
    else:
        identificador = request.GET.get('paciente', '')
    if identificador:
        if not identificador.isascii() or not identificador.isdecimal() or len(identificador) > 18:
            from django.http import Http404
            raise Http404('Paciente inválido')
        paciente = get_object_or_404(Paciente, pk=int(identificador))
    elif request.method == 'POST':
        from django.http import Http404
        raise Http404('Selecione um paciente')
    else:
        paciente = pacientes.first()
    registro = Anamnese.objects.filter(paciente=paciente).first() if paciente else None
    form = AnamneseForm(request.POST if request.method == 'POST' else None, instance=registro)
    if paciente and request.method == 'POST' and form.is_valid():
        Anamnese.objects.update_or_create(paciente=paciente, defaults=form.cleaned_data)
        messages.success(request, 'Anamnese atualizada com sucesso.' if registro else 'Anamnese cadastrada com sucesso.')
        return redirect(f'{reverse("anamnese")}?paciente={paciente.pk}')
    return render(request, 'anamnese.html', {'pacientes': pacientes, 'paciente': paciente, 'registro': registro, 'form': form, 'editar': request.method == 'POST' or request.GET.get('editar') == '1' or registro is None})
