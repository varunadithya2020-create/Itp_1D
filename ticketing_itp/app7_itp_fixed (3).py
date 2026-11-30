import streamlit as st
from datetime import date, time
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

def format_clock(value):
    return value.strftime("%I:%M %p").lstrip("0")


def show_image(path):
    """Show an image, or a friendly placeholder if the file is missing."""
    if Path(path).is_file():
        st.image(str(path), width="stretch")
    else:
        st.caption(f"🖼️ Image not found: {Path(path).name} (add it to the assets folder)")


st.set_page_config(
    page_title="Gardens by the Bay | Singapore",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ------------------------------ BACKEND DATA ------------------------------
# Prices transcribed from the supplied pricing sheet (SGD).
RATES = {
    "Flower Dome": {
        "Singapore Resident": {"Adult": 12, "Child (3–12)": 8, "Senior": 8},
        "Non-Resident": {"Adult": 17, "Child (3–12)": 13, "Senior": 13},   # resident price + S$5
    },
    "Cloud Forest": {
        "Singapore Resident": {"Adult": 26, "Child (3–12)": 22, "Senior": 22},
        "Non-Resident": {"Adult": 31, "Child (3–12)": 27, "Senior": 27},   # resident price + S$5
    },
    "Floral Fantasy": {
        "Singapore Resident": {"Adult": 12, "Child (3–12)": 8, "Senior": 8},
        "Non-Resident": {"Adult": 24, "Child (3–12)": 16, "Senior": 16},
    },
}
COMBO_RATES = {
    "Singapore Resident": {"Adult": 34, "Child (3–12)": 26, "Senior": 29},
    "Non-Resident": {"Adult": 46, "Child (3–12)": 32, "Senior": 34},   # senior: resident S$29 + S$5
}
WEEKEND_SURCHARGE = 15  # SGD per ticket on Saturdays and Sundays
ASSET_DIR = Path(__file__).resolve().parent / "assets"

# Singapore MOM holidays currently published for 2026 and 2027.
PUBLIC_HOLIDAYS = {
    date(2026, 1, 1): "New Year's Day",
    date(2026, 2, 17): "Chinese New Year",
    date(2026, 2, 18): "Chinese New Year",
    date(2026, 3, 21): "Hari Raya Puasa",
    date(2026, 4, 3): "Good Friday",
    date(2026, 5, 1): "Labour Day",
    date(2026, 5, 27): "Hari Raya Haji",
    date(2026, 5, 31): "Vesak Day",
    date(2026, 6, 1): "Vesak Day (observed)",
    date(2026, 8, 9): "National Day",
    date(2026, 8, 10): "National Day (observed)",
    date(2026, 11, 8): "Deepavali",
    date(2026, 11, 9): "Deepavali (observed)",
    date(2026, 12, 25): "Christmas Day",
    date(2027, 1, 1): "New Year's Day",
    date(2027, 2, 6): "Chinese New Year",
    date(2027, 2, 7): "Chinese New Year",
    date(2027, 2, 8): "Chinese New Year (observed)",
    date(2027, 3, 10): "Hari Raya Puasa",
    date(2027, 3, 26): "Good Friday",
    date(2027, 5, 1): "Labour Day",
    date(2027, 5, 17): "Hari Raya Haji",
    date(2027, 5, 20): "Vesak Day",
    date(2027, 8, 9): "National Day",
    date(2027, 10, 28): "Deepavali",
    date(2027, 12, 25): "Christmas Day",
}

# Published maintenance days. Future dates are added when Gardens by the Bay publishes them.
CLOSURES = {
    "Flower Dome": {
        date(2026, 11, 16), date(2027, 1, 12), date(2027, 2, 2), date(2027, 3, 2),
        date(2027, 4, 13), date(2027, 5, 24), date(2027, 6, 30), date(2027, 7, 13),
        date(2027, 8, 17), date(2027, 9, 14), date(2027, 10, 5), date(2027, 11, 2),
    },
    "Cloud Forest": {
        date(2026, 11, 17), date(2027, 1, 19), date(2027, 2, 23), date(2027, 3, 23),
        date(2027, 4, 27), date(2027, 5, 11), date(2027, 6, 29), date(2027, 7, 27),
        date(2027, 8, 24), date(2027, 9, 28), date(2027, 10, 26), date(2027, 11, 16),
    },
    "Floral Fantasy": {
        date(2026, 12, 1), date(2027, 1, 20), date(2027, 2, 24), date(2027, 3, 24),
        date(2027, 4, 28), date(2027, 5, 12), date(2027, 7, 21), date(2027, 8, 11),
        date(2027, 9, 1), date(2027, 10, 13), date(2027, 11, 17),
    },
}

ATTRACTIONS = {
    "Flower Dome": {
        "tagline": "Step Into a World of Perpetual Spring",
        "description": "Discover the world’s largest glass greenhouse, where a breathtaking collection of flowers and plants awaits. Wander through beautifully curated gardens inspired by Mediterranean landscapes, South African savannahs and desert regions, with ever-changing floral displays throughout the year.",
        "home_image": "flower-dome-home.png",
        "gallery": ["flower-dome-gallery-1.png", "flower-dome-gallery-2.png", "flower-dome-gallery-3.png"],
        "peak_hours": "12:00 pm–4:00 pm",
        "video": "-ePYuaJlYfc",
        "hours": "Daily, 9:00 am–9:00 pm",
        "last_entry": time(20, 30),
        "opens": time(9, 0),
        "duration": "About 1 hour",
        "address": "Flower Dome, Gardens by the Bay, Singapore",
        "event": "Seasonal floral displays change throughout the year. Check the official site for the current display.",
        "url": "https://www.gardensbythebay.com.sg/en/things-to-do/attractions/flower-dome.html",
    },
    "Cloud Forest": {
        "tagline": "Journey Into a Misty Mountain Paradise",
        "description": "Step into a magical world of mist-covered greenery, featuring one of the world’s tallest indoor waterfalls. Explore lush mountain landscapes along elevated walkways, uncover fascinating plant life and enjoy spectacular panoramic views of the gardens and Marina Bay.",
        "home_image": "cloud-forest-home.png",
        "gallery": ["cloud-forest-gallery-1.png", "cloud-forest-gallery-2.png", "cloud-forest-gallery-3.png"],
        "peak_hours": "11:00 am–2:00 pm and 4:00 pm–7:00 pm",
        "video": "5XL4fJWrVD8",
        "hours": "Daily, 9:00 am–9:00 pm",
        "last_entry": time(20, 0),
        "opens": time(9, 0),
        "duration": "About 1 hour",
        "address": "Cloud Forest, Gardens by the Bay, Singapore",
        "event": "Cloud Forest currently features Jurassic World: The Experience. Check the official site for current exhibits.",
        "url": "https://www.gardensbythebay.com.sg/en/things-to-do/attractions/cloud-forest.html",
    },
    "Floral Fantasy": {
        "tagline": "Let Your Imagination Bloom",
        "description": "Rediscover your sense of wonder in a whimsical world of flowers and imagination! Wander through enchanting garden landscapes filled with suspended floral displays, colourful arrangements and delightful surprises. With ever-changing themed showcases and special collaborations, every visit offers something magical for visitors of all ages.",
        "home_image": "floral-fantasy-home.png",
        "gallery": ["floral-fantasy-gallery-1.png", "floral-fantasy-gallery-2.png", "floral-fantasy-gallery-3.png"],
        "peak_hours": "No peak-hour pricing listed",
        "video": "UllMUNlRtqM",
        "hours": "Daily, 10:00 am–9:00 pm",
        "last_entry": time(20, 30),
        "opens": time(10, 0),
        "duration": "About 1 hour",
        "address": "Floral Fantasy, Bayfront Plaza, Gardens by the Bay, Singapore",
        "event": "Disney Garden of Wonder is scheduled through 14 March 2027. Check the official site for current events and prices.",
        "url": "https://www.gardensbythebay.com.sg/en/things-to-do/attractions/floral-fantasy.html",
    },
}

# ------------------------------ FRONTEND STYLE -----------------------------
def add_page_style():
    """Set a calm, high-contrast visual system for readable content."""
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');
    .stApp { background:#f4f8f6; font-family:'DM Sans','Segoe UI',sans-serif; }
    [data-testid="stHeader"] { background:rgba(244,248,246,.92); }
    [data-testid="stMainBlockContainer"] { max-width:1240px; padding-top:2rem; padding-bottom:4rem; }
    h1,h2,h3 { font-family:'Manrope','Segoe UI',sans-serif !important; color:#173b32 !important; }
    p,label,[data-testid="stMarkdownContainer"] { color:#263b35; line-height:1.7; }
    [data-testid="stCaptionContainer"] { color:#52665f; }
    [data-testid="stImage"] img { border-radius:16px; box-shadow:0 10px 28px rgba(21,58,46,.14); }
    [data-testid="stVerticalBlockBorderWrapper"] { background:#fff; border:1px solid #dce8e2; border-radius:20px; padding:1rem 1.1rem; box-shadow:0 12px 30px rgba(21,58,46,.07); }
    div.stButton>button { border-radius:12px; border:1px solid #9fc9b7; background:#176b52; color:white; font-weight:700; min-height:2.8rem; }
    div.stButton>button:hover { background:#10563f; color:white; }
    [data-testid="stTabs"] button { color:#176b52 !important; font-weight:700; }
    [data-testid="stMetric"] { background:#edf6f1; border-radius:16px; padding:1rem 1.25rem; }
    [data-testid="stMetric"] label,[data-testid="stMetricValue"] { color:#123d30 !important; }
    [data-testid="stAlert"] { border-radius:14px; }
    /* Green buttons: white text (the generic markdown rule above would otherwise turn it dark) */
    div.stButton > button, div.stButton > button *,
    [data-testid^="stBaseButton-secondary"], [data-testid^="stBaseButton-secondary"] *,
    [data-testid^="stBaseButton-primary"], [data-testid^="stBaseButton-primary"] * { color:#ffffff !important; }
    /* Links and icons that were pale on the light page */
    [data-testid="stMarkdownContainer"] a { color:#0b5cad !important; font-weight:600; }
    [data-testid="stIconMaterial"] { color:#173b32 !important; }
    [data-testid="stHeader"] button, [data-testid="stHeader"] span { color:#173b32 !important; }
    /* Hover tooltips, including the number-input error ("Number is below the allowed range..."): white text on a solid background */
    [data-testid="stTooltipErrorContent"] { background:#b3261e !important; border-radius:8px; }
    [data-testid="stTooltipContent"] { background:#173b32 !important; border-radius:8px; }
    [data-testid="stTooltipErrorContent"], [data-testid="stTooltipErrorContent"] *,
    [data-testid="stTooltipContent"], [data-testid="stTooltipContent"] * { color:#ffffff !important; }
    /* Message boxes: solid background + white text, so they stay readable in light and dark themes */
    [data-testid="stAlertContainer"]:has([data-testid="stAlertContentInfo"])    { background:#1f5f99 !important; border-radius:14px; }
    [data-testid="stAlertContainer"]:has([data-testid="stAlertContentError"])   { background:#b3261e !important; border-radius:14px; }
    [data-testid="stAlertContainer"]:has([data-testid="stAlertContentWarning"]) { background:#8a5a00 !important; border-radius:14px; }
    [data-testid="stAlertContainer"]:has([data-testid="stAlertContentSuccess"]) { background:#1b7a4b !important; border-radius:14px; }
    [data-testid="stAlertContentInfo"], [data-testid="stAlertContentInfo"] *,
    [data-testid="stAlertContentError"], [data-testid="stAlertContentError"] *,
    [data-testid="stAlertContentWarning"], [data-testid="stAlertContentWarning"] *,
    [data-testid="stAlertContentSuccess"], [data-testid="stAlertContentSuccess"] * { color:#ffffff !important; }
    [data-testid="stAlertContentInfo"] a, [data-testid="stAlertContentError"] a,
    [data-testid="stAlertContentWarning"] a, [data-testid="stAlertContentSuccess"] a { text-decoration:underline; }
    </style>
    """, unsafe_allow_html=True)

def open_attraction(name):
    st.session_state.selected_attraction = name
    st.session_state.page = "attraction"


def go_home():
    st.session_state.page = "home"


def render_home():
    """Landing page with the supplied attraction photographs."""
    st.markdown("**SINGAPORE · GARDENS BY THE BAY**")
    st.title("A garden adventure, your way")
    st.markdown("Explore three distinct garden worlds. Choose an attraction to see its gallery, visitor details and ticket estimates.")
    st.divider()
    st.header("Explore the attractions")
    columns = st.columns(3, gap="large")
    for column, (name, details) in zip(columns, ATTRACTIONS.items()):
        with column:
            with st.container(border=True):
                show_image(ASSET_DIR / details["home_image"])
                st.subheader(name)
                st.markdown(f"*{details['tagline']}*")
                st.markdown(details["description"])
                st.button(f"Explore {name} →", key=f"explore_{name.lower().replace(' ', '_')}", on_click=open_attraction, args=(name,), width="stretch")
    st.divider()
    st.info("Select an attraction to view its photo gallery, description, opening information and ticket options.")


CATEGORIES = ["Adult", "Child (3–12)", "Senior"]
OFFERS = ["No offer", "Family (10% off)", "Group of 8 or more (12% off)", "Birthday (50% off one ticket)"]


def money(value):
    """Round to whole cents (half-up) so every line adds up exactly."""
    return Decimal(str(value)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def calculate_estimate(rate, counts, visit_date, residency, offer, birthday_guest=None):
    """Pure pricing logic (no Streamlit calls), so it is easy to test.

    Order of calculation:
      1. base price   = sum of (quantity x listed price) for each ticket type
      2. surcharge    = WEEKEND_SURCHARGE per ticketed guest on Sat/Sun
      3. discounts    = each calculated on the BASE price only (never on the surcharge)
      4. final price  = base + surcharge - discounts   (discounts capped at the base price)
    Guests whose ticket type has no listed price are excluded from every step.
    """
    notes, lines = [], []
    base, tickets = Decimal("0"), 0
    for cat in CATEGORIES:
        qty, unit = counts[cat], rate.get(cat)
        if unit is None:
            if qty:
                notes.append(f"A {cat.lower()} ticket price is not listed for this ticket type; those guests are excluded from this estimate.")
            lines.append((cat, qty, None, Decimal("0")))
            continue
        amount = money(unit) * qty
        lines.append((cat, qty, money(unit), amount))
        base += amount
        tickets += qty

    weekend = visit_date.weekday() >= 5
    surcharge = money(WEEKEND_SURCHARGE) * tickets if weekend else Decimal("0")

    discounts = []  # (label, amount)
    if offer == "Family (10% off)":
        if counts["Adult"] >= 2 and counts["Child (3–12)"] >= 1:
            discounts.append(("Family discount (10% of base price)", money(base * Decimal("0.10"))))
        else:
            notes.append("Family offer needs at least 2 adults and 1 child.")
    elif offer == "Group of 8 or more (12% off)":
        if tickets >= 8:
            discounts.append(("Group discount (12% of base price)", money(base * Decimal("0.12"))))
        else:
            notes.append("Group offer needs at least 8 priced tickets.")
    elif offer == "Birthday (50% off one ticket)":
        unit = rate.get(birthday_guest)
        if birthday_guest and counts.get(birthday_guest) and unit is not None:
            discounts.append((f"Birthday discount (50% of one {birthday_guest.lower()} ticket)", money(money(unit) * Decimal("0.5"))))
        else:
            notes.append("Birthday offer needs a birthday guest who has a priced ticket in this booking.")

    cny_applied = residency == "Singapore Resident" and visit_date.month == 2 and base > 0
    if cny_applied:
        discounts.append(("Chinese New Year offer (10% of base price)", money(base * Decimal("0.10"))))

    total_discount = min(sum((a for _, a in discounts), Decimal("0")), base)
    return {
        "lines": lines, "base": base, "tickets": tickets, "weekend": weekend,
        "surcharge": surcharge, "discounts": discounts, "total_discount": total_discount,
        "total": base + surcharge - total_discount, "notes": notes, "cny_applied": cny_applied,
    }


def render_ticket_tab(name):
    """Estimate ticket costs using supplied prices and visitor selections."""
    today = date.today()
    try:
        latest_date = today.replace(year=today.year + 10)
    except ValueError:
        latest_date = today.replace(year=today.year + 10, month=2, day=28)
    st.header("Choose your tickets")
    left, right = st.columns([1.1, 0.9], gap="large")
    with left:
        with st.container(border=True):
            residency = st.radio("Visitor type", ["Singapore Resident", "Non-Resident"], horizontal=True, key="residency")
            ticket_kind = st.radio("Ticket option", ["This attraction", "Flower Dome + Cloud Forest combo"], key="ticket_kind")
            visit_date = st.date_input("Visit date", value=today, min_value=today, max_value=latest_date, key="visit_date")
            visit_time = st.time_input("Approximate arrival time", value=time(10, 0), key="visit_time")
            adult_count = st.number_input("Adults", min_value=0, step=1, value=1, key="adult_count")
            child_count = st.number_input("Children (ages 3–12)", min_value=0, step=1, value=0, key="child_count")
            senior_count = st.number_input("Seniors", min_value=0, step=1, value=0, key="senior_count")
            counts = {"Adult": int(adult_count), "Child (3–12)": int(child_count), "Senior": int(senior_count)}
            offer = st.selectbox("Eligible offer", OFFERS, key="offer")
            birthday_guest = None
            if offer.startswith("Birthday"):
                options = [c for c in CATEGORIES if counts[c]] or CATEGORIES
                birthday_guest = st.selectbox("Who has the birthday?", options, key="birthday_guest")
    with right:
        with st.container(border=True):
            st.subheader("Your estimate")
            rate = COMBO_RATES[residency] if ticket_kind == "Flower Dome + Cloud Forest combo" else RATES[name].get(residency)
            if rate is None:
                st.warning("Standalone non-resident pricing is not listed for this attraction. The combo rate is available in the supplied price sheet.")
            else:
                result = calculate_estimate(rate, counts, visit_date, residency, offer, birthday_guest)
                for note in result["notes"]:
                    st.warning(note)
                if result["tickets"] == 0:
                    st.info("Add at least one priced ticket to see an estimate.")
                else:
                    if result["cny_applied"]:
                        st.success("Chinese New Year offer applied: 10% off local tickets." + (" Floral Fantasy also features a special flower display." if name == "Floral Fantasy" else ""))
                    st.metric("Estimated total", f"S${result['total']:.2f}")
                    rows = ["| Item | Calculation | Amount |", "|---|---|---:|"]
                    for cat, qty, unit, amount in result["lines"]:
                        if qty:
                            rows.append(f"| {cat} | {qty} × S${unit:.2f} | S${amount:.2f} |" if unit is not None else f"| {cat} | {qty} × price not listed | excluded |")
                    rows.append(f"| **Base price** | | **S${result['base']:.2f}** |")
                    if result["weekend"]:
                        rows.append(f"| Weekend surcharge | {result['tickets']} × S${WEEKEND_SURCHARGE} | S${result['surcharge']:.2f} |")
                    for label, amount in result["discounts"]:
                        rows.append(f"| {label} | | −S${amount:.2f} |")
                    rows.append(f"| **Final price** | | **S${result['total']:.2f}** |")
                    st.markdown("\n".join(rows))
            st.info(f"Peak hours: {ATTRACTIONS[name]['peak_hours']}. Weekday tickets are listed as S$15 cheaper than weekends.")
            st.markdown("**Deals**\n- Family: 10% off the total base price.\n- Groups of 8 or more: 12% off the total base price.\n- Birthday: 50% off the birthday guest’s ticket.")
            if ticket_kind == "Flower Dome + Cloud Forest combo":
                st.caption("Combo rates: local adult S$34, child S$26, senior S$29; foreign adult S$46, child S$32, senior S$34.")
            covered = ["Flower Dome", "Cloud Forest"] if ticket_kind == "Flower Dome + Cloud Forest combo" else [name]
            for place in covered:
                if visit_date in CLOSURES.get(place, set()):
                    st.error(f"{place} is listed as closed for maintenance on this date.")
                elif visit_time < ATTRACTIONS[place]["opens"]:
                    st.warning(f"{place} opens at {format_clock(ATTRACTIONS[place]['opens'])}.")
                elif visit_time >= ATTRACTIONS[place]["last_entry"]:
                    st.warning(f"Last admission for {place} is {format_clock(ATTRACTIONS[place]['last_entry'])}.")
            if visit_date.year > 2027:
                st.caption("Maintenance closure dates are listed here through 2027. Check the official site for later dates.")
            holiday_name = PUBLIC_HOLIDAYS.get(visit_date)
            if holiday_name: st.info(f"{holiday_name} in Singapore. It may be busier than usual.")
            elif visit_date.weekday() >= 5: st.info("Weekend visit: it may be busier than usual.")
            elif visit_date.year not in (2026,2027): st.caption("Singapore public holidays are listed here for 2026–2027; later dates are not classified.")
            st.markdown("**Shuttle:** the supplied sheet lists a free ride for seniors and a discounted rate for other visitors. Confirm current shuttle fares onsite.")

def render_visit_tab(name):
    details = ATTRACTIONS[name]
    st.header("Plan your visit")
    with st.container(border=True):
        st.markdown(f"- **Opening hours:** {details['hours']}\n- **Last admission:** {format_clock(details['last_entry'])}\n- **Suggested visit:** {details['duration']}")
        st.info(details["event"])
        st.markdown(f"[See the official {name} page]({details['url']})")

def render_map_tab(name):
    details = ATTRACTIONS[name]
    maps_query = details["address"].replace(" ", "+")
    st.markdown(f"**Location:** {details['address']}")
    st.markdown(f"[Open {name} in Google Maps](https://www.google.com/maps/search/?api=1&query={maps_query})")
    st.markdown("**Gardens shuttle:** Bayfront Plaza ↔ Active Garden ↔ Flower Dome. Daily 9:00 am–9:00 pm; last ride at 8:45 pm.")
    st.markdown("[Official maps and getting around](https://www.gardensbythebay.com.sg/en/plan-your-visit/getting-here.html) · [Shuttle and visitor services](https://www.gardensbythebay.com.sg/en/plan-your-visit/amenities-and-services.html)")


def render_attraction(name):
    """Attraction detail page with supplied photos, description and visitor tools."""
    details = ATTRACTIONS[name]
    header_left, header_right = st.columns([0.2,0.8])
    with header_left: st.button("← All attractions", on_click=go_home, key="back_home")
    with header_right: st.markdown("<div style='text-align:right;letter-spacing:.15em;font-size:.8rem;font-weight:700;color:#176b52;padding-top:.8rem'>GARDENS BY THE BAY · SINGAPORE</div>", unsafe_allow_html=True)
    st.title(name)
    st.subheader(details["tagline"])
    st.header("Gallery")
    gallery_columns = st.columns(len(details["gallery"]), gap="medium")
    for column, image_name in zip(gallery_columns, details["gallery"]):
        with column: show_image(ASSET_DIR / image_name)
    with st.container(border=True):
        st.header("About this attraction")
        st.markdown(details["description"])
    st.divider()
    tickets_tab, visit_tab, map_tab = st.tabs(["🎟️ Tickets & offers", "🌿 Plan your visit", "📍 Map & shuttle"])
    with tickets_tab: render_ticket_tab(name)
    with visit_tab: render_visit_tab(name)
    with map_tab: render_map_tab(name)
    with st.expander("Seasonal offers and ticket combinations"):
        st.markdown("The supplied price sheet includes a Chinese New Year discount for local tickets and a Flower Dome + Cloud Forest combo.")
        st.markdown("[View Gardens by the Bay promotions](https://www.gardensbythebay.com.sg/en/promotions.html)")


# ------------------------------ APP ROUTING -------------------------------
if "page" not in st.session_state:
    st.session_state.page = "home"
if "selected_attraction" not in st.session_state:
    st.session_state.selected_attraction = "Flower Dome"

add_page_style()
if st.session_state.page == "home":
    render_home()
else:
    selected = st.session_state.selected_attraction
    render_attraction(selected)
