# common/templatetags/common_tags.py

from django import template
from django.conf import settings
from django.urls import translate_url
from django.utils.translation import gettext_lazy as _
from urllib.parse import unquote

register = template.Library()

# Nomes exibidos nas breadcrumbs para cada trecho de URL conhecido.
# Trechos ausentes daqui caem na regra antiga (capitalização do próprio trecho).
NOMES_BREADCRUMBS = {
    "indicadores": _("Indicadores Gerais"),
    "cartilhas": _("Cartilhas do GID"),
    "creditos": _("Créditos"),
    "pesquisa": _("Pesquisa"),
    "producao": _("Produção"),
    "impacto": _("Impacto"),
    "colaboracao": _("Colaboração"),
    "pessoal": _("Pessoal"),
    "pessoal_discentes": _("Discentes"),
    "pessoal_docentes": _("Docentes"),
    "posgrad": _("Programas"),
    "posgrad_ufrj": _("Geral"),
    "ppgs": _("Individual"),
    "rankings": _("Rankings"),
    "academicos": _("Acadêmicos"),
    "sustentabilidade": _("Sustentabilidade"),
}

# Prefixos de idioma usados nas URLs (o idioma padrão não tem prefixo)
PREFIXOS_IDIOMA = {codigo for codigo, _nome in settings.LANGUAGES if codigo != settings.LANGUAGE_CODE}


@register.simple_tag(takes_context=True)
def url_no_idioma(context, codigo_idioma):
    """
    Retorna a URL da página atual no idioma informado.
    Uso: <a href="{% url_no_idioma 'en' %}">EN</a>
    """
    return translate_url(context['request'].get_full_path(), codigo_idioma)

@register.simple_tag(takes_context=True)
def breadcrumbs(context):
    request = context['request']
    path = request.path

    #print(f"DEBUG: request.path = {path}")  # <---- DEBUG

    parts = [unquote(p) for p in path.strip('/').split('/') if p]
    #print(f"DEBUG: parts = {parts}")  # <---- DEBUG

    breadcrumbs = []

    # O prefixo de idioma (ex: /en/) entra nas URLs, mas não vira um item da breadcrumb
    url = '/'
    if parts and parts[0] in PREFIXOS_IDIOMA:
        url += parts.pop(0) + '/'

    # Adiciona "Início" sempre como primeiro item
    breadcrumbs.append((_("Início"), url))

    for part in parts:
        url += part + '/'
        name = NOMES_BREADCRUMBS.get(part) or part.replace('-', ' ').replace('_', ' ').capitalize()
        breadcrumbs.append((name, url))

    return breadcrumbs

@register.inclusion_tag('common/partials/_abas_componente.html', takes_context=True)
def render_abas(context, abas, abas_id="default-abas"):
    """
    Renderiza um componente de abas Bootstrap.

    A variável 'abas' deve ser uma lista de dicionários. Cada dicionário DEVE conter:
    - 'id': um identificador único para a aba.
    - 'label': o texto que aparece no botão da aba.
    - 'icone': a classe do ícone usado no botão da aba (ex: 'fas fa-user') - Opcional.
    - 'titulo': o título que aparece dentro do conteúdo da aba.
    - 'template_name': o caminho para o template que contém o conteúdo da aba.
    """

    ctx = context.flatten()  # pega todas as variáveis do contexto pai
    ctx.update({
        'abas': abas,
        'abas_id': abas_id,
    }) # adiciona o contexto das abas
    return ctx