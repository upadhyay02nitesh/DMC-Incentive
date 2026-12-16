from flask import Blueprint, abort, current_app, redirect, render_template, request, url_for

from content import experiences as experiences_content
from content import islands as islands_content
from content import services as services_content
from content import site as site_content
from forms import EventBriefForm, RfpForm, CallbackForm

main = Blueprint("main", __name__)


def travel_context():
    """What partials/travel_map.html needs: islands, per-island travel data, labels."""
    return {
        "travel": {isle["slug"]: islands_content.travel_for(isle) for isle in islands_content.ISLANDS},
        "modes": islands_content.TRAVEL_MODES,
        "connected": site_content.CONNECTED,
    }


@main.route("/")
def index():
    return render_template(
        "index.html",
        hero=site_content.HERO,
        home=site_content.HOME,
        islands=islands_content.ISLANDS,
        plan=services_content.PLAN,
        signature=experiences_content.SIGNATURE_EXPERIENCES,
        testimonials=site_content.TESTIMONIALS,
        map_heading="Where we work",
        **travel_context(),
    )


@main.route("/where-it-all-begins")
def where_it_all_begins():
    return render_template("where_it_all_begins.html", story=site_content.OUR_STORY)


@main.route("/designed-around-you")
def designed_around_you():
    return render_template(
        "designed_around_you.html",
        wwd=site_content.WHAT_WE_DO,
        plan=services_content.PLAN,
        handle=services_content.HANDLE,
    )


@main.route("/connected-to-the-caribbean")
def connected():
    return render_template("connected.html", islands=islands_content.ISLANDS, **travel_context())


@main.route("/explore-our-islands")
def islands_index():
    return render_template(
        "islands_index.html",
        islands=islands_content.ISLANDS,
        explore=site_content.EXPLORE_OUR_CARIBBEAN,
        home=site_content.HOME,
    )


@main.route("/explore-our-islands/<slug>")
def island_detail(slug):
    island = islands_content.get_island(slug)
    if island is None:
        abort(404)
    return render_template(
        "island_detail.html",
        island=island,
        next_island=islands_content.next_island(slug),
        island_index=islands_content.ISLANDS.index(island) + 1,
        island_count=len(islands_content.ISLANDS),
        connections=islands_content.CONNECTIONS.get(slug, []),
    )


@main.route("/your-caribbean-journey")
def journey():
    return render_template(
        "journey.html",
        signature_intro=experiences_content.SIGNATURE_INTRO,
        signature=experiences_content.SIGNATURE_EXPERIENCES,
    )


# Retired pages (revision brief, Dec 2026): old links land somewhere useful.
@main.route("/endless-creations")
def endless_creations():
    return redirect(url_for("main.islands_index"), code=301)


@main.route("/envision-your-experience")
def envision():
    return redirect(url_for("main.designed_around_you"), code=301)


def _prefill_message():
    """Brief message pre-filled from an experience or group-arrivals link."""
    sig = experiences_content.SIGNATURE_BY_SLUG.get(request.args.get("experience", ""))
    if sig:
        return f"I'd like to know more about “{sig['title']}” in {sig['island']} for my group."
    if request.args.get("topic") == "arrivals":
        isle = islands_content.get_island(request.args.get("island", ""))
        where = f" to {isle['name']}" if isle else ""
        return f"I'd like help planning our group's arrivals{where}. Our guests are travelling from: "
    return None


@main.route("/lets-connect")
def connect():
    brief_form = EventBriefForm()
    message = _prefill_message()
    if message and not brief_form.message.data:
        brief_form.message.data = message
    return render_template(
        "connect.html",
        content=site_content.CONNECT,
        contact=site_content.CONTACT,
        brief_form=brief_form,
        rfp_form=RfpForm(),
        callback_form=CallbackForm(),
        teams_booking_url=current_app.config.get("TEAMS_BOOKING_URL"),
        whatsapp_number=current_app.config.get("WHATSAPP_NUMBER"),
        active_tab="brief",
    )
