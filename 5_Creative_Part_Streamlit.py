from pathlib import Path
from urllib.parse import urlencode

import pandas as pd
import streamlit as st
import re
import plotly.express as px



# 1. Load the dataset
st.set_page_config(page_title="Music Discovery System", page_icon="🎵", layout="wide")

heights = [12, 30, 50, 69, 84, 91, 90, 80, 61, 37, 12, 35, 53, 64, 67, 62, 53, 42, 30, 20,
           12, 18, 22, 26, 30, 33, 36, 37, 34, 25]
bars = "".join(f"<rect x='{i * 14}' y='{50 - h / 2}' width='7' height='{h}' rx='3.5'/>"
               for i, h in enumerate(heights))
wave = ("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='420' height='100'>"
        f"<g fill='%231DB954' fill-opacity='0.18'>{bars}</g></svg>")

st.markdown(f"""
<style>
.stApp {{
    background:
        url("{wave}") repeat-x 0 40px / 630px 150px,
        url("{wave}") repeat-x 0 100% / 630px 150px fixed,
        linear-gradient(180deg, #1E5631 0px, #121212 450px) #121212;
}}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<style>
[data-testid="stHeader"] {background: transparent;}
[data-testid="stToolbar"], [data-testid="stDecoration"] {display: none;}
.stApp, .stApp p, .stApp label, .stApp h1, .stApp h2, .stApp h3 {color: #FFFFFF;}
.grey {color: #B3B3B3 !important;}

/* Menus and search bar */
[data-testid="stSelectbox"] [role="group"] {background-color: #282828; border: 1px solid #535353; border-radius: 8px;}
[data-testid="stSelectbox"] [role="group"]:focus-within {border: 2px solid #1DB954;}
[data-testid="stSelectbox"] input, [data-testid="stSelectbox"] button {color: #FFFFFF;}
[data-testid="stSelectbox"] input::placeholder {color: #B3B3B3;}
[data-testid="stSelectbox"] svg {fill: #1DB954;}
[data-testid="stSelectboxVirtualDropdown"] {background-color: #282828; border: 1px solid #535353;}
[data-testid="stSelectboxVirtualDropdown"] [role="option"] {color: #FFFFFF;}
[data-testid="stSelectboxVirtualDropdown"] [role="option"][data-focused],
[data-testid="stSelectboxVirtualDropdown"] [role="option"][data-hovered] {background-color: #383838;}
[data-testid="stSelectboxVirtualDropdown"] [role="option"][aria-selected="true"] {background-color: #173F27;}

/* Buttons */
.stButton button {background-color: #282828; color: #FFFFFF; border: 1px solid #535353; border-radius: 500px;}
.stButton button:hover {background-color: #383838; color: #FFFFFF; border-color: #FFFFFF;}
.stButton button[kind="primary"] {background-color: #1DB954; color: #121212; border: none; font-weight: bold;}
.stButton button[kind="primary"]:hover {background-color: #1ED760; color: #121212; transform: scale(1.04);}

/* Tabs (artist page) */
[data-baseweb="tab"] {color: #B3B3B3;}
[data-baseweb="tab"][aria-selected="true"] {color: #FFFFFF;}
[data-baseweb="tab-highlight"] {background-color: #1DB954;}

/* Pills: genre, language and type */
.pill {display: inline-block; background-color: #2A2A2A; color: #FFFFFF; border-radius: 500px;
       padding: 3px 12px; margin: 2px 3px; font-size: 13px;}

/* Artist cards */
[class*="st-key-card"] {background-color: #181818; border-radius: 12px; padding: 18px;
                        transition: transform 0.2s, background-color 0.2s;}
[class*="st-key-card"]:hover {background-color: #202020; transform: translateY(-4px);}
.photo {display: block; width: 200px; margin: 10px auto 12px auto;}
.photo img {width: 200px; height: 200px; object-fit: cover; border-radius: 50%;
            box-shadow: 0 8px 24px rgba(0, 0, 0, 0.6); transition: box-shadow 0.2s;}
.photo img:hover {box-shadow: 0 0 0 3px #1DB954;}

/* Same colours and border on every card, sizes go down: 1st > 2nd > 3rd */
[class*="st-key-card"] {border: 2px solid #1DB954;}

/* Podium: the photo sits above the card, bottom-aligned, so bigger photos stick up higher */
.podium {height: 290px; display: flex; align-items: flex-end; justify-content: center; margin-bottom: 14px;}
.podium .photo {margin: 0;}
.podium .photo img {border: 3px solid #1DB954; box-shadow: 0 0 28px rgba(29, 185, 84, 0.35);}
.podium .p0 {width: 270px;}
.podium .p0 img {width: 270px; height: 270px;}
.podium .p1 {width: 220px;}
.podium .p1 img {width: 220px; height: 220px;}
.podium .p2 {width: 160px;}
.podium .p2 img {width: 160px; height: 160px;}

/* Tracks */
.track {display: flex; align-items: center; background-color: #242424; border-radius: 8px; padding: 8px 12px;
        margin-bottom: 6px; text-decoration: none !important;}
.track:hover {background-color: #2E2E2E;}
.track.matched {background-color: #173F27;}
.track .number {color: #B3B3B3; width: 22px; font-size: 16px;}
.track .info {flex: 1; overflow: hidden;}
.track .title {color: #FFFFFF; font-size: 15px; display: block; white-space: nowrap; overflow: hidden; text-overflow: ellipsis;}
.track .streams {color: #B3B3B3; font-size: 13px;}
</style>
""", unsafe_allow_html=True)

folder = Path(__file__).parent
csv_path = folder / "datasets" / "artist_streams_full.csv"
if not csv_path.is_file():
    csv_path = folder / "artist_streams_full.csv"
if not csv_path.is_file():
    st.error("Place artist_streams_full.csv next to this Python file or in the datasets folder.")
    st.stop()

df = pd.read_csv(csv_path, sep=",")

# Wikipedia link of each artist (from the coordinates dataset)
wiki = pd.read_csv(csv_path.parent / "artist_streams_coordinates.csv", sep=",")
wiki = wiki[["Artist ID", "Wikipedia URL"]].drop_duplicates("Artist ID")
df = df.merge(wiki, on="Artist ID", how="left")

# Keep only the video in each YouTube link (drop the "&list=..." playlist part)
for i in range(1, 4):
    df[f"Top Song {i} Video"] = df[f"Top Song {i} Video"].str.split("&").str[0]


# 2. Points
def assign_points(df, genre=None, language=None, artist_type=None, era=None, gender=None, country=None):
    data = df.copy()
    data["Points"] = 0

    if genre:
        data["Points"] += 4 * (data["Primary Genre"] == genre)
    if language:
        data["Points"] += 3 * (data["Primary Language"] == language)
    if era:
        data["Points"] += 2 * data["Debut Year"].between(*era)
    if country:
        data["Points"] += 2 * (data["Country of Origin"] == country)
    if artist_type:
        data["Points"] += 1 * (data["Artist Type"] == artist_type)
    if gender:
        data["Points"] += 1 * (data["Sex"] == gender)

    return data


# 3. Pick three artists
def pick_three(df, genre=None, language=None, artist_type=None, era=None, gender=None, country=None, mode="popular", n=3):
    """Returns the chosen artists and True/False (someone matches every choice)."""
    data = assign_points(df, genre, language, artist_type, era, gender, country)

    # Points of an artist that meets every choice (e.g. Pop + English = 4 + 3 = 7)
    max_points = 4 * bool(genre) + 3 * bool(language) + 2 * bool(era) + 2 * bool(country) + bool(artist_type) + bool(gender)
    found = (data["Points"] == max_points).any()

    # Nobody matches every choice: suggest other artists of the same genre
    if not found and genre:
        data = data[data["Primary Genre"] == genre]

    # Exclude artists with 0 points (unless nobody has points)
    if data["Points"].max() > 0:
        data = data[data["Points"] > 0]

    if mode == "random":
        chosen = data.sample(n=min(n, len(data)))
    else:
        # popular: most streams first | hidden: fewest streams first
        chosen = data.sort_values(["Points", "Total Streams"],
                                  ascending=[False, mode == "hidden"]).head(n)

    return chosen, found


def heading(found, genre=None):
    """Title of the results screen."""
    if found:
        return "Your recommendations"
    if genre:
        return f"No artists match all your choices. Other {genre} artists:"
    return "No artists match all your choices. Closest artists:"


# 4. Artist profile
def artist_profile(row):
    tracks = []
    for i in range(1, 4):
        # Skip songs that the web scraping could not get
        if pd.isna(row[f"Top Song {i}"]) or pd.isna(row[f"Top Song {i} Streams"]):
            continue
        title = row[f"Top Song {i}"]
        streams = int(row[f"Top Song {i} Streams"])
        video = row[f"Top Song {i} Video"]
        tracks.append((title, streams, video))

    return {
        "name": row["Artist Name"],
        "genre": row["Primary Genre"],
        "debut": str(row["Debut Year"]),
        "language": row["Primary Language"],
        "type": row["Artist Type"],
        "country": row["Country of Origin"],
        "image_url": row["Artist Image"],
        "wikipedia": row["Wikipedia URL"],
        "tracks": tracks,
    }


# 5. Search bar and recommendations

def make_catalog(data):
    catalog = []
    for position in range(len(data)):
        profile = artist_profile(data.iloc[position])
        name = profile["name"]
        catalog.append(((position, None), name))
    return catalog


def search_profile(data, key):
    position, song = key
    profile = artist_profile(data.iloc[position])
    profile["matched_track"] = song
    return profile


def recommended_profiles(data, questions, indices):
    answers = {key: options[indices[i]][1] for i, (_, key, options) in enumerate(questions)}
    chosen, found = pick_three(data, **answers)
    return [artist_profile(row) for _, row in chosen.iterrows()], heading(found, answers["genre"])


# 6. Streamlit interface
def text(content, css_class="", size=None, align="left"):
    """Writes a line of HTML text with the app colours."""
    style = f"text-align: {align}; margin: 0 0 4px 0;" + (f" font-size: {size}px;" if size else "")
    st.markdown(f"<p class='{css_class}' style='{style}'>{content}</p>", unsafe_allow_html=True)


def short(number):
    """3560815745 -> 3.6B, 245000000 -> 245M"""
    if number >= 1_000_000_000:
        return f"{number / 1_000_000_000:.1f}B"
    return f"{number / 1_000_000:.0f}M"


def pills(words):
    return "".join(f"<span class='pill'>{word}</span>" for word in words)


def tracks_html(artist):
    """The three track rows as HTML (used by the card and the artist page)."""
    html = ""
    for i, (song, streams, video) in enumerate(artist["tracks"]):
        matched = " matched" if artist.get("matched_track") == i else ""
        html += (f"<div class='track{matched}'>"
                 f"<span class='number'>{i + 1}</span>"
                 f"<span class='info'><span class='title'>{song}</span>"
                 f"<span class='streams'>{short(streams)} streams</span></span>""</div>")
    return html


def artist_card(n, artist):
    """One card. The photo (circle) sits above the card; first recommendation's card is the biggest."""
    # Click the photo to open the artist's Wikipedia page
    photo = f"<img src='{artist['image_url']}'>"
    if pd.notna(artist["wikipedia"]):
        photo = f"<a class='photo p{n}' href='{artist['wikipedia']}' target='_blank'>{photo}</a>"
    else:
        photo = f"<span class='photo p{n}'>{photo}</span>"
    st.markdown(f"<div class='podium'>{photo}</div>", unsafe_allow_html=True)

    with st.container(key=f"card{n}"):
        text(f"<b>{artist['name']}</b>", size=30 if n == 0 else 24, align="center")

        text(pills([artist["genre"], artist["language"], artist["type"]]), align="center")
        details = f"Debut {artist['debut']}"
        if pd.notna(artist["country"]):
            details += f"  ·  {artist['country']}"
        text(details, "grey", 14, "center")

        # Opens the artist page
        if st.button("View Videos", key=f"profile{n}", width="stretch"):
            st.session_state["artist"] = artist
            st.rerun()

        st.write("")
        text("<b>Top tracks</b>")
        st.markdown(tracks_html(artist), unsafe_allow_html=True)


def show_results(profiles, title):
    if st.button("← Back"):
        del st.session_state["results"]
        st.rerun()

    text(f"<b>{title}</b>", size=26, align="center")
    st.write("")

    # Up to 3 cards, centred. With 3 results: podium order (2nd, 1st, 3rd)
    if len(profiles) == 3:
        cards = st.columns([1, 1.4, 1], gap="medium")
        order = [1, 0, 2]
    else:
        space = (3 - len(profiles)) / 2
        cards = st.columns([space] + [1] * len(profiles) + [space], gap="medium")[1:-1]
        order = range(len(profiles))
    for column, n in zip(cards, order):
        with column:
            artist_card(n, profiles[n])


def millions(x):
    return f"{x:,.0f} M" if pd.notna(x) else "n/a"


def artist_page(artist):
    """Artist page: photo, metrics and the three music videos."""
    if st.button("← Back to results"):
        del st.session_state["artist"]
        st.rerun()

    # Full row of the artist (streams columns are not in the profile dict)
    a = df[df["Artist Name"] == artist["name"]].iloc[0]

    col_img, col_info = st.columns([1, 3], gap="large")
    with col_img:
        if pd.notna(artist["image_url"]):
            st.image(artist["image_url"], width=260)
    with col_info:
        st.subheader(artist["name"])
        text(pills([artist["genre"], artist["language"], artist["type"]]))
        details = f"Debut {artist['debut']}"
        if pd.notna(artist["country"]):
            details += f"  ·  {artist['country']}"
        text(details, "grey", 14)
        st.write("")

        m1, m2, m3 = st.columns(3)
        m1.metric("Total streams", millions(a["Total Streams"]))
        rank = int((df["Total Streams"] > a["Total Streams"]).sum()) + 1
        m2.metric("Ranking position", f"#{rank}")
        share = a["Feature Streams"] / a["Total Streams"] if a["Total Streams"] else None
        m3.metric("Share from features", f"{share:.0%}" if share is not None else "n/a")

    st.markdown("## Most streamed songs")
    for i, (song, streams, video) in enumerate(artist["tracks"], start=1):
        st.markdown(f"**{i}. {song}** — {streams:,} streams")
        if pd.notna(video):
            st.video(video)
            st.caption(f"If the video doesn't load: [open on YouTube]({video})")
        else:
            st.caption("Music video unavailable")

def app():
    # Artist page: stays open until the user clicks Back to results.
    if "artist" in st.session_state:
        artist_page(st.session_state["artist"])
        return

    # Keep the same results until the user clicks Back, even in Random mode.
    if "results" in st.session_state:
        show_results(*st.session_state["results"])
        return

    def all_options(column):
        return [("Any", None)] + [
            (str(v), v)
            for v in sorted(df[column].dropna().unique())
        ]

    questions = [
        ("Genre", "genre", all_options("Primary Genre")),
        ("Language", "language", all_options("Primary Language")),
        ("Artist type", "artist_type", [
            ("Any", None),
            ("Solo", "Solo"),
            ("Group", "Group"),
        ]),
        ("Singer gender", "gender", [
            ("Any", None),
            ("Female", "Female"),
            ("Male", "Male"),
        ]),
        ("Era", "era", [
            ("Any", None),
            ("Before 1980", (1900, 1979)),
            ("1980s", (1980, 1989)),
            ("1990s", (1990, 1999)),
            ("2000 to 2004", (2000, 2004)),
            ("2005 to 2009", (2005, 2009)),
            ("2010 to 2014", (2010, 2014)),
            ("2015 to 2019", (2015, 2019)),
            ("2020 onwards", (2020, 2100)),
        ]),
        ("Country", "country", all_options("Country of Origin")),
        ("I'm looking for", "mode", [
            ("Most listened to", "popular"),
            ("Hidden gems", "hidden"),
            ("Random", "random"),
        ]),
    ]

    # The form sits in the middle of the page, like in Pygame
    _, middle, _ = st.columns([1, 2, 1])
    with middle:
        st.write("")
        text("🎧", size=44, align="center")
        text("<b>Discover your next artist</b>", size=34, align="center")
        text(f"{len(df)} artists  ·  {df['Primary Genre'].nunique()} genres  ·  "
             f"{df['Primary Language'].nunique()} languages", "grey", align="center")
        st.write("")

        # Suggestions appear while typing
        if "catalog" not in st.session_state:
            st.session_state["catalog"] = make_catalog(df)
        catalog = st.session_state["catalog"]
        labels = [label for key, label in catalog]
        choice = st.selectbox("Search", labels, index=None, label_visibility="collapsed",
                              placeholder="🔍  Search for an artist")
        if choice:
            key = catalog[labels.index(choice)][0]
            st.session_state["results"] = ([search_profile(df, key)], "Search result")
            st.rerun()

        text("Or choose your preferences below", "grey", align="center")
        st.write("")

        # Keep the answers when the user returns from the results screen.
        if "indices" not in st.session_state:
            st.session_state["indices"] = [0] * len(questions)
        indices = st.session_state["indices"]

        for i, (title, key, options) in enumerate(questions):
            labels = [label for label, value in options]
            label_column, field_column = st.columns([1, 2], vertical_alignment="center")
            with label_column:
                text(title)
            with field_column:
                choice = st.selectbox(title, labels, index=indices[i], key=key,
                                      label_visibility="collapsed")
            indices[i] = labels.index(choice)

        st.write("")
        _, button_column, _ = st.columns([1, 1, 1])
        with button_column:
            if st.button("Recommend", type="primary", width="stretch"):
                st.session_state["results"] = recommended_profiles(df, questions, indices)
                st.rerun()
        text("Choose a search result or click Recommend.", "grey", 14, "center")


app()
