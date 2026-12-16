from django.conf import settings
from django.urls import NoReverseMatch, reverse
from django.utils.translation import get_language, override


def whatsapp(request):
    """Expose WhatsApp contact constants to all templates."""
    return {
        'WHATSAPP_NUMBER': settings.WHATSAPP_NUMBER,
        'WHATSAPP_DISPLAY': settings.WHATSAPP_DISPLAY,
    }


def languages(request):
    """Language switcher: the URL of the current page in every language.

    Django's translate_url() cannot do this job here: it resolves the current
    path with the language that is active at that moment, and /ar/... only
    resolves while Arabic is active. So we reverse the current view again
    under each language instead.
    """
    match = getattr(request, "resolver_match", None)
    current = get_language()
    links = []
    for code, name in settings.LANGUAGES:
        url = "/"
        if match is not None and match.url_name:
            try:
                with override(code):
                    url = reverse(
                        match.view_name,
                        args=match.args,
                        kwargs=match.kwargs,
                    )
            except NoReverseMatch:
                url = "/"
        links.append({
            "code": code,
            "short": code.split("-")[0].upper(),
            "name": name,
            "url": url,
            "active": code == current,
        })
    return {"LANGUAGE_LINKS": links}
