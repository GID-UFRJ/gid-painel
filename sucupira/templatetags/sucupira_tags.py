# sucupira/templatetags/sucupira_tags.py

from django import template
from django.utils.translation import gettext as _
from sucupira.models import (
    ProgramaGrandeArea, GrauCurso, DiscenteSituacao,
    ProgramaModalidade, DocenteCategoria, DocenteBolsaProdutividade, Ano,
    ProgramaConceito
)

register = template.Library()

# Caminho base para os filtros atômicos para evitar repetição
PATH_FILTROS_ATOMicos = "common/partials/filtros/"

def agrupamentos_disponiveis_individuos():
    # Função (e não constante) para que os rótulos sejam traduzidos no idioma da requisição
    return {
        _('Sexo'): 'sexo',
        _('Nacionalidade'): 'nacionalidade',
        _('Faixa Etária'): 'faixa_etaria',
    }


# =============================================================================
# TAG PARA A SEÇÃO "PESSOAL" (GERAL)
# =============================================================================
@register.inclusion_tag("common/partials/_layout_de_filtros_dinamico.html", takes_context=True)
def render_filtros_pessoal(context, tipo, url_grafico, grafico_id, spinner_id, grafico_html, plotter_name, nome_plot):
    """
    Monta o formulário de filtros para a seção "Pessoal" compondo filtros atômicos.
    """
    ctx = { "url_grafico": url_grafico, 
           "grafico_id": grafico_id, 
           "spinner_id": spinner_id, 
           "grafico_html": grafico_html,
           #"plotter_name": plotter_name,
           "plotter_name": "sucupira",
           "nome_plot": nome_plot,
           "programa_id": None,
             }
    
    lista_de_filtros = []
    agrupamentos_disponiveis = {}

    if tipo == "discentes":
        lista_de_filtros = [
            f"{PATH_FILTROS_ATOMicos}_filtro_ano_inicial.html",
            f"{PATH_FILTROS_ATOMicos}_filtro_ano_final.html",
            f"{PATH_FILTROS_ATOMicos}_filtro_tipo_grafico.html",
            f"{PATH_FILTROS_ATOMicos}_filtro_agrupamento.html",
            f"{PATH_FILTROS_ATOMicos}_filtro_grande_area.html",
            f"{PATH_FILTROS_ATOMicos}_filtro_grau_curso.html",
            f"{PATH_FILTROS_ATOMicos}_filtro_situacao.html",
        ]
        ctx.update({
            "grandes_areas": ProgramaGrandeArea.objects.all(), 
            "graus_curso": GrauCurso.objects.all(),
            "situacoes": DiscenteSituacao.objects.all(),
        })
        agrupamentos_disponiveis = agrupamentos_disponiveis_individuos()

    elif tipo == "docentes":
        lista_de_filtros = [
            f"{PATH_FILTROS_ATOMicos}_filtro_ano_inicial.html",
            f"{PATH_FILTROS_ATOMicos}_filtro_ano_final.html",
            f"{PATH_FILTROS_ATOMicos}_filtro_tipo_grafico.html",
            f"{PATH_FILTROS_ATOMicos}_filtro_agrupamento.html",
            f"{PATH_FILTROS_ATOMicos}_filtro_grande_area.html",
            f"{PATH_FILTROS_ATOMicos}_filtro_modalidade.html",
            f"{PATH_FILTROS_ATOMicos}_filtro_categoria_docente.html",
            f"{PATH_FILTROS_ATOMicos}_filtro_bolsa_produtividade.html",
        ]
        ctx.update({
            "grandes_areas": ProgramaGrandeArea.objects.all(), "modalidades": ProgramaModalidade.objects.all(),
            "categorias": DocenteCategoria.objects.all(), "bolsas": DocenteBolsaProdutividade.objects.all(),
        })
        agrupamentos_disponiveis = agrupamentos_disponiveis_individuos()

    elif tipo == 'sunburst':
        lista_de_filtros = [ f"{PATH_FILTROS_ATOMicos}_filtro_ano_unico.html" ]
        ctx.update({"anos_disponiveis": Ano.objects.all().order_by('-ano_valor')})

    elif tipo == "top_paises_discentes":
        lista_de_filtros = [ f"{PATH_FILTROS_ATOMicos}_filtro_limite.html" ]
    
    elif tipo == "top_paises_docentes":
        lista_de_filtros = [ f"{PATH_FILTROS_ATOMicos}_filtro_limite.html" ]

    else:
        raise ValueError(f"Tipo de filtro inválido para 'pessoal': {tipo}")

    ctx['lista_de_filtros'] = lista_de_filtros
    ctx['agrupamentos_disponiveis'] = agrupamentos_disponiveis
    return ctx


# =============================================================================
# TAG PARA A SEÇÃO "POSGRAD_UFRJ" (todas as PPGs da UFRJ)
# =============================================================================

@register.inclusion_tag("common/partials/_layout_de_filtros_dinamico.html", takes_context=True)
def render_filtros_posgrad_ufrj(context, tipo, url_grafico, grafico_id, spinner_id, grafico_html, plotter_name, nome_plot):
    """
    Monta o formulário de filtros para a seção "Pessoal" compondo filtros atômicos.
    """
    ctx = { "url_grafico": url_grafico, 
           "grafico_id": grafico_id, 
           "spinner_id": spinner_id, 
           "grafico_html": grafico_html,
           #"plotter_name": plotter_name,
           "plotter_name": "sucupira",
           "nome_plot": nome_plot,
           "programa_id": None,
             }
    
    lista_de_filtros = []
    agrupamentos_disponiveis = {}

    if tipo == "programas_contagem":
        lista_de_filtros = [
            f"{PATH_FILTROS_ATOMicos}_filtro_ano_inicial.html",
            f"{PATH_FILTROS_ATOMicos}_filtro_ano_final.html",
            f"{PATH_FILTROS_ATOMicos}_filtro_tipo_grafico.html",
            f"{PATH_FILTROS_ATOMicos}_filtro_agrupamento.html",
            f"{PATH_FILTROS_ATOMicos}_filtro_modalidade.html",
            f"{PATH_FILTROS_ATOMicos}_filtro_grande_area.html",
        ]
        ctx.update({
            "grandes_areas": ProgramaGrandeArea.objects.all(), 
            "modalidades": ProgramaModalidade.objects.all()
        })
        agrupamentos_disponiveis = {
            _('Conceito CAPES'): 'conceito',
            _('PPG em Rede'): 'in_rede',
            # Adicione aqui se tiver mais agrupamentos para este tipo
        }

    else:
        # Adicione outros 'elif' para outros tipos de gráfico nesta seção, se houver
        raise ValueError(f"Tipo de filtro inválido para 'posgrad_ufrj': {tipo}")

    ctx['lista_de_filtros'] = lista_de_filtros
    ctx['agrupamentos_disponiveis'] = agrupamentos_disponiveis
    return ctx


# =============================================================================
# TAG PARA A SEÇÃO "PPG DETALHE"
# =============================================================================
@register.inclusion_tag("common/partials/_layout_de_filtros_dinamico.html", takes_context=True)
def render_filtros_ppg_detalhe(context, tipo, url_grafico, grafico_id, spinner_id, grafico_html, plotter_name, nome_plot, programa_id):
    """
    Monta o formulário de filtros para a seção "PPG Detalhe" compondo filtros atômicos.
    """
    ctx = { "url_grafico": url_grafico, "grafico_id": grafico_id, "spinner_id": spinner_id, "grafico_html": grafico_html,
            #"plotter_name": plotter_name, 
            "plotter_name": "sucupira",
            "nome_plot": nome_plot, 
            "programa_id": programa_id
       }  
    
    lista_de_filtros = []
    agrupamentos_disponiveis = {}

    if tipo == "discentes":
        lista_de_filtros = [
            f"{PATH_FILTROS_ATOMicos}_filtro_ano_inicial.html", 
            f"{PATH_FILTROS_ATOMicos}_filtro_ano_final.html",
            f"{PATH_FILTROS_ATOMicos}_filtro_tipo_grafico.html", 
            f"{PATH_FILTROS_ATOMicos}_filtro_agrupamento.html",
            f"{PATH_FILTROS_ATOMicos}_filtro_grau_curso.html", 
            f"{PATH_FILTROS_ATOMicos}_filtro_situacao.html",
        ]
        ctx.update({"graus_curso": GrauCurso.objects.all(), 
                    "situacoes": DiscenteSituacao.objects.all()})
        agrupamentos_disponiveis = agrupamentos_disponiveis_individuos()

    elif tipo == "docentes":
        lista_de_filtros = [
            f"{PATH_FILTROS_ATOMicos}_filtro_ano_inicial.html", 
            f"{PATH_FILTROS_ATOMicos}_filtro_ano_final.html",
            f"{PATH_FILTROS_ATOMicos}_filtro_tipo_grafico.html", 
            f"{PATH_FILTROS_ATOMicos}_filtro_agrupamento.html",
            f"{PATH_FILTROS_ATOMicos}_filtro_categoria_docente.html", 
            f"{PATH_FILTROS_ATOMicos}_filtro_bolsa_produtividade.html",
        ]
        ctx.update({"categorias": DocenteCategoria.objects.all(), "bolsas": DocenteBolsaProdutividade.objects.all()})
        agrupamentos_disponiveis = agrupamentos_disponiveis_individuos()

    elif tipo == "media_titulacao":
        lista_de_filtros = [
            f"{PATH_FILTROS_ATOMicos}_filtro_ano_inicial.html", f"{PATH_FILTROS_ATOMicos}_filtro_ano_final.html",
            f"{PATH_FILTROS_ATOMicos}_filtro_tipo_grafico.html",
            f"{PATH_FILTROS_ATOMicos}_filtro_agrupamento.html", f"{PATH_FILTROS_ATOMicos}_filtro_grau_curso.html",
        ]
        ctx.update({"graus_curso": GrauCurso.objects.all()})
        agrupamentos_disponiveis = agrupamentos_disponiveis_individuos()

    
    elif tipo == "conceito_programa":
        lista_de_filtros = []
        #lista_de_filtros = [
        #    f"{PATH_FILTROS_ATOMicos}_filtro_ano_inicial.html", f"{PATH_FILTROS_ATOMicos}_filtro_ano_final.html",
        #]

    else:
        raise ValueError(f"Tipo de filtro inválido para 'ppg_detalhe': {tipo}")
        
    ctx['lista_de_filtros'] = lista_de_filtros
    ctx['agrupamentos_disponiveis'] = agrupamentos_disponiveis
    return ctx