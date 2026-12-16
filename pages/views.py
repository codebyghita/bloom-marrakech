from django.http import Http404
from django.shortcuts import render
from django.utils.translation import gettext_lazy as _

# One flower list for every request builder (riads, restaurants, hotels).
# Replace a name here and all pages follow.
FLOWERS = [
    ("roses", _("Garden Roses")),
    ("jasmine", _("Jasmine")),
    ("orange_blossom", _("Orange Blossom")),
    ("peonies", _("Peonies")),
    ("orchids", _("Orchids")),
    ("hydrangea", _("Hydrangea")),
    ("bougainvillea", _("Bougainvillea")),
    ("olive", _("Olive & Eucalyptus")),
]

TIME_WINDOWS = [
    {"value": "morning", "label": _("Morning (09:00 – 12:00)")},
    {"value": "afternoon", "label": _("Afternoon (14:00 – 18:00)")},
]

FREQUENCIES = [
    {"value": "one_off", "label": _("One-off installation")},
    {"value": "weekly", "label": _("Weekly")},
    {"value": "twice_month", "label": _("Twice a month")},
    {"value": "monthly", "label": _("Monthly")},
]


def home(request):
    """Render the home page."""
    return render(request, 'pages/home.html')


def riads(request):
    """Render the riad floral concierge page."""
    builder = {
        "eyebrow": _("Direct Medina Dispatch"),
        "title": _("Reserve Your Riad Curation"),
        "subtitle": _(
            "Choose your flowers, the quantity of each stem and the date you "
            "would like them. We confirm the quote on WhatsApp — nothing is "
            "charged here."
        ),
        "venue_label": _("Riad Name"),
        "venue_placeholder": _("e.g. Riad Jardin Secret"),
        "venue_word": _("Riad"),
        "date_label": _("Delivery Date"),
        "date_word": _("Date"),
        "option_label": _("Time Window"),
        "options": TIME_WINDOWS,
        "areas": [_("Patio"), _("Suite"), _("Rooftop"), _("Fountain")],
        "intro": _("Hello BLOOM, I would like a floral request for my riad."),
    }
    return render(request, 'pages/riads.html', {"builder": builder, "flowers": FLOWERS})


def restaurants(request):
    """Render the restaurant scenography page."""
    builder = {
        "eyebrow": _("Atelier Direct Liaison"),
        "title": _("Plan Your Seasonal Residency"),
        "subtitle": _(
            "Choose the chapters you want to dress, the flowers and the stems "
            "for each one. We confirm the quote on WhatsApp — nothing is "
            "charged here."
        ),
        "venue_label": _("Restaurant / Venue Name"),
        "venue_placeholder": _("e.g. La Famille"),
        "venue_word": _("Restaurant"),
        "date_label": _("Installation Date"),
        "date_word": _("Date"),
        "option_label": _("Time Window"),
        "options": TIME_WINDOWS,
        "areas": [_("Ceiling"), _("Structure"), _("Table"), _("Detail")],
        "intro": _("Hello BLOOM, I would like a floral request for my restaurant."),
    }
    return render(request, 'pages/restaurants.html', {"builder": builder, "flowers": FLOWERS})


def hotels(request):
    """Render the hotel and palace residency page."""
    builder = {
        "eyebrow": _("Hospitality Concierge"),
        "title": _("Configure Your Hotel Residency"),
        "subtitle": _(
            "Choose the zones you want dressed, the flowers and the stems for "
            "each one, and how often you want them refreshed. We confirm the "
            "quote on WhatsApp — nothing is charged here."
        ),
        "venue_label": _("Hotel / Palace Name"),
        "venue_placeholder": _("e.g. La Mamounia"),
        "venue_word": _("Hotel"),
        "date_label": _("Start Date"),
        "date_word": _("Start"),
        "option_label": _("Service Frequency"),
        "options": FREQUENCIES,
        "areas": [_("Grand Lobby"), _("VIP Suite"), _("Poolside & Terraces"), _("Restaurant & Spa")],
        "intro": _("Hello BLOOM, I would like a floral request for my hotel."),
    }
    return render(request, 'pages/hotels.html', {"builder": builder, "flowers": FLOWERS})


# ---------------------------------------------------------------------------
# BOUQUET COLLECTION — individuals. One bouquet per order, paid by card.
# Prices and zone fees are PLACEHOLDERS until Nouamane sends the real list.
# They live only here: change a number and every page follows.
# ---------------------------------------------------------------------------
BOUQUETS = [
    {
        "slug": "signature-rose",
        "name": _("The Signature Rose"),
        "type": _("In a vase"),
        "price": 1200,
        "image": "images/bouquet-signature-rose.jpg",
        "tagline": _("Red roses, cymbidium orchids, moss"),
        "description": _(
            "Our house signature: a deep crimson dome of garden roses, two "
            "cymbidium orchids and a moss cushion, set in a tall glass vase."
        ),
    },
    {
        "slug": "coral-atelier",
        "name": _("Coral Atelier"),
        "type": _("Hand-tied"),
        "price": 780,
        "image": "images/bouquet-coral-atelier.jpg",
        "tagline": _("Coral roses, gypsophila, silk ribbon"),
        "description": _(
            "Hand-tied coral roses under a veil of gypsophila, wrapped in pale "
            "pink paper and finished with a silk ribbon."
        ),
    },
    {
        "slug": "ivory-garden",
        "name": _("Ivory Garden"),
        "type": _("Hand-tied"),
        "price": 950,
        "image": "images/bouquet-ivory-garden.jpg",
        "tagline": _("Peach roses, ranunculus, eucalyptus"),
        "description": _(
            "Peach and cream roses with ranunculus and soft eucalyptus, wrapped "
            "in textured ivory paper and tied by hand."
        ),
    },
    {
        "slug": "bridal-cream",
        "name": _("Bridal Cream"),
        "type": _("Hand-tied"),
        "price": 1450,
        "image": "images/bouquet-bridal-cream.jpg",
        "tagline": _("Cream roses, ranunculus, olive branches"),
        "description": _(
            "A bridal bouquet of cream garden roses, baby ranunculus and olive "
            "leaves, bound with hand-dyed silk."
        ),
    },
    {
        "slug": "royal-urn",
        "name": _("Royal Urn"),
        "type": _("In a vase"),
        "price": 1800,
        "image": "images/bouquet-royal-urn.jpg",
        "tagline": _("White roses, amaranthus, antique brass"),
        "description": _(
            "A cascading composition of white roses and amaranthus in a "
            "hand-hammered antique brass urn, made for an entrance hall."
        ),
    },
    {
        "slug": "pampas-olive",
        "name": _("Pampas & Olive"),
        "type": _("Dried"),
        "price": 690,
        "image": "images/bouquet-pampas-olive.jpg",
        "tagline": _("Pampas, olive branches, preserved roses"),
        "description": _(
            "Dried pampas, olive branches and preserved roses, arranged to last "
            "for months without water."
        ),
    },
]

# Delivery areas and fees in MAD. Gueliz = 30 is confirmed; the rest are
# placeholders to be replaced with Nouamane's real zone list.
DELIVERY_ZONES = [
    {"value": "gueliz", "label": _("Gueliz"), "fee": 30},
    {"value": "hivernage", "label": _("Hivernage"), "fee": 40},
    {"value": "medina", "label": _("Medina"), "fee": 45},
    {"value": "agdal", "label": _("Agdal"), "fee": 50},
    {"value": "targa", "label": _("Targa"), "fee": 60},
    {"value": "palmeraie", "label": _("Palmeraie"), "fee": 70},
    {"value": "other", "label": _("Other area (we confirm)"), "fee": 90},
]


def _mad(amount):
    """Format a price the way the design system asks: 2 400 MAD.

    The U+2066/U+2069 pair (LRI...PDI) is an invisible bidi isolate: without it
    an Arabic page renders "810 MAD" as "MAD 810".
    """
    return "\u2066" + f"{amount:,}".replace(",", "\u00a0") + " MAD" + "\u2069"


for _bouquet in BOUQUETS:
    _bouquet["price_display"] = _mad(_bouquet["price"])

for _zone in DELIVERY_ZONES:
    _zone["fee_display"] = _mad(_zone["fee"])


def bouquets(request):
    """Render the bouquet collection (individuals)."""
    return render(request, 'pages/bouquets.html', {"bouquets": BOUQUETS})


def bouquet_detail(request, slug):
    """Render one bouquet and its order + payment flow."""
    bouquet = next((item for item in BOUQUETS if item["slug"] == slug), None)
    if bouquet is None:
        raise Http404("Bouquet not found")
    return render(
        request,
        'pages/bouquet_detail.html',
        {"bouquet": bouquet, "zones": DELIVERY_ZONES},
    )
