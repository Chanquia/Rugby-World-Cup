import random
from itertools import combinations

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Rugby World Cup Studio Edition", layout="wide")

# ============================================================
# THEME
# ============================================================
st.markdown(
    """
    <style>
    :root {
        --bg: #0b1220;
        --panel: #121b2f;
        --panel-2: #18233d;
        --line: #2a385b;
        --text: #e8eefc;
        --muted: #9fb0d6;
        --gold: #f4c95d;
        --green: #46c37b;
        --shadow: 0 10px 30px rgba(0,0,0,.28);
    }
    html, body, [class*="css"] {
        font-family: Inter, Trebuchet MS, Arial, sans-serif;
    }
    .block-container {
        padding-top: 1.2rem;
        padding-bottom: 2rem;
        max-width: 1500px;
    }
    .hero {
        background: linear-gradient(135deg, #0f1830 0%, #162342 45%, #1c2e57 100%);
        border: 1px solid #2a385b;
        border-radius: 20px;
        padding: 20px 24px;
        color: var(--text);
        box-shadow: var(--shadow);
        margin-bottom: 18px;
    }
    .hero-title {
        font-size: 32px;
        font-weight: 800;
        letter-spacing: .3px;
        margin: 0;
    }
    .hero-sub {
        color: var(--muted);
        margin-top: 6px;
        font-size: 15px;
    }
    .section-title {
        font-size: 22px;
        font-weight: 800;
        color: var(--text);
        margin: 10px 0 12px 0;
    }
    .subtle {
        color: var(--muted);
        font-size: 13px;
    }
    .card {
        background: linear-gradient(180deg, var(--panel) 0%, var(--panel-2) 100%);
        border: 1px solid var(--line);
        border-radius: 16px;
        padding: 14px 16px;
        color: var(--text);
        box-shadow: var(--shadow);
    }
    .pool-card {
        min-height: 250px;
    }
    .pool-title {
        font-size: 18px;
        font-weight: 800;
        margin: 0 0 8px 0;
    }
    .pool-team {
        display: flex;
        align-items: center;
        gap: 8px;
        padding: 4px 0;
        color: var(--text);
    }
    .tiny-chip {
        display: inline-block;
        padding: 2px 8px;
        border-radius: 999px;
        border: 1px solid var(--line);
        background: rgba(255,255,255,.04);
        color: var(--muted);
        font-size: 11px;
        margin-bottom: 8px;
    }
    .stand-row, .result-row {
        display: grid;
        grid-template-columns: 1fr auto;
        gap: 10px;
        align-items: center;
        padding: 6px 0;
        border-bottom: 1px solid rgba(255,255,255,.06);
        font-size: 13px;
    }
    .stand-row:last-child, .result-row:last-child { border-bottom: 0; }
    .stand-pts {
        color: var(--gold);
        font-weight: 700;
    }
    .metric-strip {
        display: grid;
        grid-template-columns: repeat(4, minmax(0,1fr));
        gap: 12px;
        margin-bottom: 16px;
    }
    .metric {
        background: linear-gradient(180deg, #14203a 0%, #101a30 100%);
        border: 1px solid var(--line);
        border-radius: 14px;
        padding: 14px 16px;
        color: var(--text);
        box-shadow: var(--shadow);
    }
    .metric-label { color: var(--muted); font-size: 12px; }
    .metric-value { font-size: 28px; font-weight: 800; margin-top: 3px; }
    .metric-note { color: var(--muted); font-size: 11px; margin-top: 4px; }
    .stage-banner {
        display:flex; align-items:center; justify-content:space-between;
        background: linear-gradient(90deg, #15213e, #12203a);
        border:1px solid var(--line);
        color: var(--text);
        border-radius:14px; padding:12px 16px; margin-bottom:12px;
        box-shadow: var(--shadow);
    }
    .stage-name { font-size:18px; font-weight:800; }
    .stage-meta { color: var(--muted); font-size:13px; }
    .bracket-wrap {
        overflow-x: auto;
        background: linear-gradient(180deg, var(--panel) 0%, var(--panel-2) 100%);
        border: 1px solid var(--line);
        border-radius: 16px;
        padding: 16px;
        box-shadow: var(--shadow);
        margin-bottom: 16px;
    }
    .feed-card { max-height: 520px; overflow-y:auto; }
    .feed-item {
        padding: 10px 0;
        border-bottom: 1px solid rgba(255,255,255,.06);
        color: var(--text);
        font-size: 13px;
    }
    .feed-item:last-child { border-bottom: 0; }
    .feed-stage { color: var(--gold); font-weight: 700; font-size: 11px; text-transform: uppercase; }
    .feed-text { margin-top: 4px; }
    .champ-wrap {
        text-align:center;
        background: radial-gradient(circle at top, #24355f 0%, #111a30 60%, #0f172b 100%);
        border: 1px solid var(--line);
        border-radius: 24px;
        padding: 26px 20px 30px;
        box-shadow: var(--shadow);
        color: var(--text);
        overflow: hidden;
    }
    .champ-title { font-size: 32px; font-weight: 900; margin-bottom: 6px; }
    .champ-name { font-size: 24px; font-weight: 800; margin-bottom: 14px; }
    .champ-flag { width: 260px; border-radius: 12px; box-shadow: var(--shadow); }
    </style>
    """,
    unsafe_allow_html=True,
)

# ============================================================
# DATA
# ============================================================
FLAG_CODES = {
    "South Africa": "za",
    "New Zealand": "nz",
    "England": "gb-eng",
    "Ireland": "ie",
    "France": "fr",
    "Australia": "au",
    "Scotland": "gb-sct",
    "Argentina": "ar",
    "Wales": "gb-wls",
    "Japan": "jp",
    "Italy": "it",
    "Fiji": "fj",
    "Samoa": "ws",
    "Georgia": "ge",
    "Tonga": "to",
    "Portugal": "pt",
    "USA": "us",
    "Romania": "ro",
    "Uruguay": "uy",
    "Spain": "es",
    "Namibia": "na",
    "Chile": "cl",
    "Brazil": "br",
    "Hong Kong": "hk",
    "Kenya": "ke",
    "Zimbabwe": "zw",
    "Germany": "de",
    "Belgium": "be",
    "Netherlands": "nl",
    "South Korea": "kr",
    "Russia": "ru",
    "Canada": "ca",
}

def flag_html(team: str, size: int = 22) -> str:
    code = FLAG_CODES.get(team, "")
    if not code:
        return ""
    return f"<img src='https://flagcdn.com/w40/{code}.png' width='{size}'>"

TIER_A = [
    "South Africa", "New Zealand", "France", "Ireland",
    "England", "Scotland", "Australia", "Argentina",
]
TIER_B = [
    "Wales", "Japan", "Italy", "Fiji",
    "Samoa", "Georgia", "Tonga", "Portugal",
]
TIER_C = [
    "USA", "Romania", "Uruguay", "Spain",
    "Namibia", "Chile", "Brazil", "Hong Kong",
    "Kenya", "Zimbabwe", "Germany", "Belgium",
    "Netherlands", "South Korea", "Russia", "Canada",
]

# ============================================================
# SCORE / PROBABILITY MODEL
# ============================================================
A_VS_C_WIN = [27, 31, 34, 36, 38, 41, 45, 48, 52]
A_VS_C_LOSS = [3, 5, 6, 7, 8, 9, 10, 12, 13, 15]
STRONGER_WIN = [21, 24, 26, 27, 29, 30, 31, 33, 35]
WEAKER_LOSS = [10, 12, 13, 14, 15, 16, 17, 18, 19]
EVEN_WIN = [18, 20, 21, 23, 24, 26, 27, 29, 30, 33]
EVEN_LOSS = [12, 13, 14, 15, 16, 17, 18, 19, 20, 21]

def score_profile(win: bool, mode: str) -> int:
    if mode == "blowout":
        return random.choice(A_VS_C_WIN if win else A_VS_C_LOSS)
    if mode == "stronger":
        return random.choice(STRONGER_WIN if win else WEAKER_LOSS)
    return random.choice(EVEN_WIN if win else EVEN_LOSS)

def realistic_match_score(team_a: str, team_b: str) -> tuple[int, int]:
    while True:
        if team_a in TIER_A and team_b in TIER_C:
            if random.random() < (34 / 36):
                sa = score_profile(True, "blowout")
                sb = score_profile(False, "blowout")
            else:
                sa = score_profile(False, "stronger")
                sb = score_profile(True, "stronger")
                sa, sb = min(sa, sb), max(sa, sb)

        elif team_b in TIER_A and team_a in TIER_C:
            if random.random() < (34 / 36):
                sa = score_profile(False, "blowout")
                sb = score_profile(True, "blowout")
            else:
                sa = score_profile(True, "stronger")
                sb = score_profile(False, "stronger")
                sa, sb = max(sa, sb), min(sa, sb)

        elif (team_a in TIER_A and team_b in TIER_B) or (team_a in TIER_B and team_b in TIER_C):
            if random.random() < 0.70:
                sa = score_profile(True, "stronger")
                sb = score_profile(False, "stronger")
            else:
                sa = score_profile(False, "stronger")
                sb = score_profile(True, "stronger")

        elif (team_b in TIER_A and team_a in TIER_B) or (team_b in TIER_B and team_a in TIER_C):
            if random.random() < 0.70:
                sa = score_profile(False, "stronger")
                sb = score_profile(True, "stronger")
            else:
                sa = score_profile(True, "stronger")
                sb = score_profile(False, "stronger")

        else:
            sa = score_profile(True, "even")
            sb = score_profile(False, "even")

        if sa != sb:
            return sa, sb

# ============================================================
# TOURNAMENT CREATION
# ============================================================
def create_seeded_pools() -> dict[str, list[str]]:
    pools = {f"Pool {chr(65+i)}": [] for i in range(8)}

    seeds = TIER_A.copy()
    random.shuffle(seeds)
    for i, pool in enumerate(pools):
        pools[pool].append(seeds[i])

    remaining = TIER_B + TIER_C
    random.shuffle(remaining)
    for pool in pools:
        while len(pools[pool]) < 4:
            pools[pool].append(remaining.pop())

    return pools

def create_pool_schedule(pools: dict[str, list[str]]) -> list[dict]:
    by_pool = {}
    for pool_name, teams in pools.items():
        by_pool[pool_name] = list(combinations(teams, 2))

    schedule = []
    max_matches = max(len(v) for v in by_pool.values())
    for round_index in range(max_matches):
        for pool_name in pools.keys():
            if round_index < len(by_pool[pool_name]):
                a, b = by_pool[pool_name][round_index]
                schedule.append(
                    {
                        "phase": "Pool Stage",
                        "round_name": f"Pool Round {round_index + 1}",
                        "pool": pool_name,
                        "team_a": a,
                        "team_b": b,
                    }
                )
    return schedule

def init_state() -> None:
    pools = create_seeded_pools()
    schedule = create_pool_schedule(pools)
    standings = {pool: {team: 0 for team in teams} for pool, teams in pools.items()}

    st.session_state.sim = {
        "pools": pools,
        "pool_schedule": schedule,
        "pool_index": 0,
        "pool_results": [],
        "standings": standings,
        "knockout_stage": None,
        "knockout_pairings": [],
        "knockout_results": {
            "Round of 16": [],
            "Quarter Finals": [],
            "Semi Finals": [],
            "Final": [],
        },
        "champion": None,
        "feed": [],
        "latest_result": None,
    }

if "sim" not in st.session_state:
    init_state()

sim = st.session_state.sim

# ============================================================
# HELPERS
# ============================================================
def add_feed(stage: str, text: str) -> None:
    sim["feed"].insert(0, {"stage": stage, "text": text})
    sim["feed"] = sim["feed"][:120]

def play_match(team_a: str, team_b: str) -> tuple[int, int, str]:
    score_a, score_b = realistic_match_score(team_a, team_b)
    winner = team_a if score_a > score_b else team_b
    sim["latest_result"] = {
        "team_a": team_a,
        "score_a": score_a,
        "team_b": team_b,
        "score_b": score_b,
        "winner": winner,
        "margin": abs(score_a - score_b),
    }
    return score_a, score_b, winner

def start_knockouts() -> None:
    qualifiers = {}
    for pool_name, table in sim["standings"].items():
        ordered = sorted(table.items(), key=lambda x: x[1], reverse=True)
        qualifiers[pool_name] = (ordered[0][0], ordered[1][0])

    sim["knockout_pairings"] = [
        (qualifiers["Pool A"][0], qualifiers["Pool B"][1]),
        (qualifiers["Pool C"][0], qualifiers["Pool D"][1]),
        (qualifiers["Pool E"][0], qualifiers["Pool F"][1]),
        (qualifiers["Pool G"][0], qualifiers["Pool H"][1]),
        (qualifiers["Pool B"][0], qualifiers["Pool A"][1]),
        (qualifiers["Pool D"][0], qualifiers["Pool C"][1]),
        (qualifiers["Pool F"][0], qualifiers["Pool E"][1]),
        (qualifiers["Pool H"][0], qualifiers["Pool G"][1]),
    ]
    sim["knockout_stage"] = "Round of 16"
    add_feed("Knockout", "The Round of 16 bracket is now set.")

def advance_knockout_round() -> None:
    order = ["Round of 16", "Quarter Finals", "Semi Finals", "Final"]
    idx = order.index(sim["knockout_stage"])
    current_round = order[idx]

    winners = [m["winner"] for m in sim["knockout_results"][current_round]]

    if current_round == "Final":
        sim["champion"] = winners[0]
        sim["knockout_stage"] = None
        add_feed("Champion", f"{sim['champion']} are crowned world champions.")
        return

    next_round = order[idx + 1]
    sim["knockout_pairings"] = [(winners[i], winners[i + 1]) for i in range(0, len(winners), 2)]
    sim["knockout_stage"] = next_round
    add_feed("Knockout", f"{next_round} bracket is now set.")

def simulate_next_match() -> None:
    # Pool phase
    if sim["pool_index"] < len(sim["pool_schedule"]):
        match = sim["pool_schedule"][sim["pool_index"]]
        team_a, team_b = match["team_a"], match["team_b"]
        score_a, score_b, winner = play_match(team_a, team_b)

        sim["standings"][match["pool"]][winner] += 4
        sim["pool_results"].append(
            {
                **match,
                "score_a": score_a,
                "score_b": score_b,
                "winner": winner,
            }
        )
        sim["pool_index"] += 1
        loser = team_b if winner == team_a else team_a
        add_feed(match["round_name"], f"{winner} beat {loser} in {match['pool']}.")
        return

    # Auto-start knockouts
    if sim["pool_index"] >= len(sim["pool_schedule"]) and sim["knockout_stage"] is None and sim["champion"] is None:
        start_knockouts()
        return

    # Knockout phase
    if sim["knockout_pairings"]:
        team_a, team_b = sim["knockout_pairings"].pop(0)
        score_a, score_b, winner = play_match(team_a, team_b)

        sim["knockout_results"][sim["knockout_stage"]].append(
            {
                "team_a": team_a,
                "team_b": team_b,
                "score_a": score_a,
                "score_b": score_b,
                "winner": winner,
            }
        )
        loser = team_b if winner == team_a else team_a
        add_feed(sim["knockout_stage"], f"{winner} advance after beating {loser}.")

        if not sim["knockout_pairings"]:
            advance_knockout_round()

def simulate_next_round() -> None:
    if sim["pool_index"] < len(sim["pool_schedule"]):
        matches_this_round = len(sim["pools"])
        for _ in range(matches_this_round):
            if sim["pool_index"] < len(sim["pool_schedule"]):
                simulate_next_match()
        return

    if sim["pool_index"] >= len(sim["pool_schedule"]) and sim["knockout_stage"] is None and sim["champion"] is None:
        start_knockouts()
        return

    if sim["knockout_pairings"]:
        current = len(sim["knockout_pairings"])
        for _ in range(current):
            simulate_next_match()

def simulate_full_tournament() -> None:
    while sim["champion"] is None:
        simulate_next_match()

# ============================================================
# HERO
# ============================================================
st.markdown(
    """
    <div class='hero'>
        <div class='hero-title'>Rugby World Cup — Studio Edition</div>
        <div class='hero-sub'>Broadcast-style tournament engine with seeded pools, progressive simulation, knockout bracket, and premium presentation.</div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ============================================================
# TOP SUMMARY
# ============================================================
pool_matches_played = len(sim["pool_results"])
pool_matches_total = len(sim["pool_schedule"])
ko_matches_played = sum(len(v) for v in sim["knockout_results"].values())
current_stage = (
    sim["knockout_stage"]
    if sim["knockout_stage"]
    else ("Pool Stage" if pool_matches_played < pool_matches_total else ("Champion Crowned" if sim["champion"] else "Knockouts Ready"))
)

st.markdown(
    f"""
    <div class='metric-strip'>
        <div class='metric'>
            <div class='metric-label'>Current Stage</div>
            <div class='metric-value'>{current_stage}</div>
            <div class='metric-note'>Live tournament state</div>
        </div>
        <div class='metric'>
            <div class='metric-label'>Pool Matches</div>
            <div class='metric-value'>{pool_matches_played}/{pool_matches_total}</div>
            <div class='metric-note'>Completed group-stage fixtures</div>
        </div>
        <div class='metric'>
            <div class='metric-label'>Knockout Matches</div>
            <div class='metric-value'>{ko_matches_played}/15</div>
            <div class='metric-note'>Round of 16 through Final</div>
        </div>
        <div class='metric'>
            <div class='metric-label'>Champion</div>
            <div class='metric-value'>{sim['champion'] if sim['champion'] else '—'}</div>
            <div class='metric-note'>Displayed after the final</div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ============================================================
# CONTROLS
# ============================================================
st.markdown(
    """
    <div class='stage-banner'>
        <div>
            <div class='stage-name'>Simulation Controls</div>
            <div class='stage-meta'>Run one match, one full round, or the entire tournament.</div>
        </div>
        <div class='stage-meta'>Knockouts seed automatically when pools are complete.</div>
    </div>
    """,
    unsafe_allow_html=True,
)

c1, c2, c3, c4 = st.columns(4)
with c1:
    if st.button("Simulate Next Match", key="simulate_next_match"):
        simulate_next_match()
        st.rerun()
with c2:
    if st.button("Simulate Next Round", key="simulate_next_round"):
        simulate_next_round()
        st.rerun()
with c3:
    if st.button("Simulate Full Tournament", key="simulate_full"):
        simulate_full_tournament()
        st.rerun()
with c4:
    if st.button("Reset Tournament", key="reset_top"):
        st.session_state.clear()
        st.rerun()

# Manual knockout start button as backup / explicit control
if sim["pool_index"] >= len(sim["pool_schedule"]) and sim["knockout_stage"] is None and sim["champion"] is None:
    if st.button("Start Knockout Stage", key="start_knockout_manual"):
        start_knockouts()
        st.rerun()

# ============================================================
# KNOCKOUT BRACKET (moved up under controls)
# ============================================================
if sim["knockout_stage"] or sim["knockout_results"]["Round of 16"]:
    st.markdown("<div class='section-title'>Knockout Bracket</div>", unsafe_allow_html=True)

    def render_bracket(sim_data: dict) -> str:
        rounds = ["Round of 16", "Quarter Finals", "Semi Finals", "Final"]

        def match_box(match: dict, winner_a: bool = False, winner_b: bool = False) -> str:
            team_a = match["team_a"]
            team_b = match["team_b"]
            score_a = match["score_a"]
            score_b = match["score_b"]
            winner = match.get("winner")

            return f"""
            <div class="match-box">
                <div class="team-line {'winner-line' if winner_a else ''}">
                    <div class="team-left">{flag_html(team_a)} {team_a}</div>
                    <div>{score_a}</div>
                </div>
                <div class="team-line {'winner-line' if winner_b else ''}">
                    <div class="team-left">{flag_html(team_b)} {team_b}</div>
                    <div>{score_b}</div>
                </div>
                {f"<div class='result-pill'>{winner} advance</div>" if winner else ""}
            </div>
            """

        html = """
        <html>
        <head>
        <style>
        body {
            margin: 0;
            background: transparent;
            font-family: Inter, Trebuchet MS, Arial, sans-serif;
            color: #e8eefc;
        }
        .bracket-wrap {
            background: linear-gradient(180deg, #121b2f 0%, #18233d 100%);
            border: 1px solid #2a385b;
            border-radius: 16px;
            padding: 16px;
            box-shadow: 0 10px 30px rgba(0,0,0,.28);
            overflow-x: auto;
        }
        .bracket {
            display: flex;
            gap: 18px;
            align-items: flex-start;
            min-width: 1020px;
        }
        .round-col {
            display: flex;
            flex-direction: column;
        }
        .round-title {
            color: #f4c95d;
            font-weight: 800;
            margin: 0 0 10px 12px;
            font-size: 15px;
        }
        .match-box {
            width: 220px;
            background: linear-gradient(180deg, #141f38 0%, #11192f 100%);
            border: 1px solid #2a385b;
            border-radius: 12px;
            padding: 9px 10px;
            margin: 12px 10px;
            color: #e8eefc;
            box-shadow: 0 10px 30px rgba(0,0,0,.28);
        }
        .round-0 .match-box { margin-top: 10px; margin-bottom: 10px; }
        .round-1 .match-box { margin-top: 34px; margin-bottom: 34px; }
        .round-2 .match-box { margin-top: 82px; margin-bottom: 82px; }
        .round-3 .match-box { margin-top: 180px; margin-bottom: 180px; }
        .team-line {
            display: grid;
            grid-template-columns: 1fr auto;
            gap: 8px;
            align-items: center;
            line-height: 1.6;
            font-size: 13px;
        }
        .team-left img {
            vertical-align: middle;
            margin-right: 6px;
        }
        .winner-line {
            color: #46c37b;
            font-weight: 700;
        }
        .result-pill {
            display: inline-block;
            padding: 2px 8px;
            border-radius: 999px;
            background: rgba(244,201,93,.12);
            border: 1px solid rgba(244,201,93,.3);
            color: #f4c95d;
            font-size: 11px;
            margin-top: 8px;
        }
        </style>
        </head>
        <body>
        <div class="bracket-wrap">
            <div class="bracket">
        """

        for ridx, round_name in enumerate(rounds):
            html += f'<div class="round-col round-{ridx}"><div class="round-title">{round_name}</div>'

            matches_to_show = []
            if sim_data["knockout_results"][round_name]:
                matches_to_show = sim_data["knockout_results"][round_name]
            elif sim_data["knockout_stage"] == round_name:
                matches_to_show = [
                    {
                        "team_a": a,
                        "team_b": b,
                        "score_a": "-",
                        "score_b": "-",
                        "winner": None,
                    }
                    for a, b in sim_data["knockout_pairings"]
                ]

            for match in matches_to_show:
                winner_a = match.get("winner") == match["team_a"]
                winner_b = match.get("winner") == match["team_b"]
                html += match_box(match, winner_a, winner_b)

            html += "</div>"

        html += """
            </div>
        </div>
        </body>
        </html>
        """
        return html

    components.html(render_bracket(sim), height=760, scrolling=True)

# ============================================================
# LATEST RESULT + FEED
# ============================================================
left, right = st.columns([1.1, 0.9])

with left:
    lm = sim["latest_result"]
    if lm:
        st.markdown(
            f"""
            <div class='card'>
                <div class='tiny-chip'>Latest Result</div>
                <div class='section-title' style='margin:0 0 6px 0;'>
                    {flag_html(lm['team_a'])} {lm['team_a']} {lm['score_a']} — {lm['score_b']} {flag_html(lm['team_b'])} {lm['team_b']}
                </div>
                <div class='subtle'>Winner: <b>{lm['winner']}</b> | Winning margin: <b>{lm['margin']}</b></div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            """
            <div class='card'>
                <div class='tiny-chip'>Latest Result</div>
                <div class='subtle'>No matches have been simulated yet.</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

with right:
    feed_items = "".join(
        f"<div class='feed-item'><div class='feed-stage'>{item['stage']}</div><div class='feed-text'>{item['text']}</div></div>"
        for item in sim["feed"][:18]
    )
    st.markdown(
        f"""
        <div class='card feed-card'>
            <div class='section-title' style='margin-top:0;'>Tournament Feed</div>
            {feed_items if feed_items else "<div class='subtle'>No updates yet.</div>"}
        </div>
        """,
        unsafe_allow_html=True,
    )

# ============================================================
# POOL DRAW
# ============================================================
st.markdown("<div class='section-title'>Pool Draw</div>", unsafe_allow_html=True)

pool_items = list(sim["pools"].items())
for row in range(2):
    cols = st.columns(4)
    for col in range(4):
        idx = row * 4 + col
        pool_name, teams = pool_items[idx]
        team_html = "".join(
            f"<div class='pool-team'>{flag_html(team)} {team}</div>" for team in teams
        )
        with cols[col]:
            st.markdown(
                f"""
                <div class='card pool-card'>
                    <div class='tiny-chip'>Seeded Pool</div>
                    <div class='pool-title'>{pool_name}</div>
                    {team_html}
                </div>
                """,
                unsafe_allow_html=True,
            )

# ============================================================
# POOLS — RESULTS & STANDINGS
# ============================================================
st.markdown("<div class='section-title'>Pools — Results & Standings</div>", unsafe_allow_html=True)

for row in range(2):
    cols = st.columns(4)
    for col in range(4):
        idx = row * 4 + col
        pool_name, _teams = pool_items[idx]

        results = [m for m in sim["pool_results"] if m["pool"] == pool_name]
        standings = sorted(sim["standings"][pool_name].items(), key=lambda x: x[1], reverse=True)

        result_html = "".join(
            f"<div class='result-row'><div>{flag_html(m['team_a'])} {m['team_a']} {m['score_a']} - {m['score_b']} {flag_html(m['team_b'])} {m['team_b']}</div><div class='stand-pts'>{m['winner']}</div></div>"
            for m in results
        )
        standings_html = "".join(
            f"<div class='stand-row'><div>{flag_html(team)} {team}</div><div class='stand-pts'>{pts} pts</div></div>"
            for team, pts in standings
        )

        with cols[col]:
            st.markdown(
                f"""
                <div class='card pool-card'>
                    <div class='pool-title'>{pool_name}</div>
                    <div class='tiny-chip'>Results</div>
                    {result_html if result_html else "<div class='subtle'>No results yet.</div>"}
                    <div style='height:10px'></div>
                    <div class='tiny-chip'>Standings</div>
                    {standings_html}
                </div>
                """,
                unsafe_allow_html=True,
            )

# ============================================================
# CHAMPION FLOURISH
# ============================================================
if sim["champion"]:
    champ = sim["champion"]
    flag_code = FLAG_CODES[champ]

    st.markdown(
        f"""
        <div class='section-title'>Champion</div>
        <div class='champ-wrap'>
            <div class='champ-title'>🏆 WORLD CHAMPION 🏆</div>
            <div class='champ-name'>{champ}</div>
            <img class='champ-flag' src='https://flagcdn.com/w320/{flag_code}.png'>
        </div>
        """,
        unsafe_allow_html=True,
    )