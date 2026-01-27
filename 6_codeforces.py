import streamlit as st
import requests
import time
from datetime import datetime, timedelta

st.set_page_config(page_title="CF Practice Tracker", layout="wide")

CF_API = "https://codeforces.com/api"

# ------------------ HELPERS ------------------

def cf_get(endpoint, params=None):
    r = requests.get(f"{CF_API}/{endpoint}", params=params)
    data = r.json()
    if data["status"] != "OK":
        raise Exception(data)
    return data["result"]

def get_user_info(handle):
    return cf_get("user.info", {"handles": handle})[0]

def get_user_submissions(handle):
    return cf_get("user.status", {"handle": handle})

def solved_last_7_days(subs):
    week_ago = datetime.utcnow() - timedelta(days=7)
    solved = set()

    for s in subs:
        if s.get("verdict") == "OK":
            t = datetime.utcfromtimestamp(s["creationTimeSeconds"])
            if t >= week_ago:
                p = s["problem"]
                solved.add(f'{p["contestId"]}{p["index"]}')
    return solved

def get_problemset():
    return cf_get("problemset.problems")["problems"]

def recommend_problems(problemset, rating, solved, n=5):
    candidates = [
        p for p in problemset
        if "rating" in p
        and rating - 200 <= p["rating"] <= rating + 200
        and f'{p["contestId"]}{p["index"]}' not in solved
    ]
    return candidates[:n]

# ------------------ UI ------------------

st.title("🎯Codeforces Practice Tracker")

handle = st.text_input("Enter your Codeforces handle")

if handle:
    try:
        user = get_user_info(handle)
        subs = get_user_submissions(handle)
        solved_7 = solved_last_7_days(subs)

        st.success(f"{user['handle']} | Rating: {user.get('rating', 'Unrated')}")

        st.subheader("Problems solved in last 7 days")
        st.write(len(solved_7))

        # -------- FRIENDS --------
        st.subheader("👥 Friends activity (manual)")
        friends = st.text_input("Enter friend handles (comma separated)")

        if friends:
            for f in friends.split(","):
                f = f.strip()
                try:
                    fsubs = get_user_submissions(f)
                    fsolved = solved_last_7_days(fsubs)
                    st.write(f"**{f}** → {len(fsolved)} problems")
                except:
                    st.warning(f"Could not load {f}")

        # -------- PRACTICE MODE --------
        st.divider()
        st.subheader("Practice Mode")

        if "practice_started" not in st.session_state:
            st.session_state.practice_started = False

        if st.button("START PRACTICE"):
            st.session_state.practice_started = True
            st.session_state.start_time = time.time()

            problemset = get_problemset()
            st.session_state.practice_problems = recommend_problems(
                problemset,
                user.get("rating", 800),
                solved_7
            )

        if st.session_state.practice_started:
            elapsed = int(time.time() - st.session_state.start_time)
            st.metric("⏱ Time elapsed (seconds)", elapsed)

            completed = 0
            latest_subs = get_user_submissions(handle)
            solved_now = solved_last_7_days(latest_subs)

            col1,col2=st.columns(2)

            with col1:
                st.subheader("📘 Assigned Problems")

                for p in st.session_state.practice_problems:
                    pid = f'{p["contestId"]}{p["index"]}'
                    solved_flag = pid in solved_now
                    if solved_flag:
                        completed += 1

                    st.write(
                        f'{"✅" if solved_flag else "⬜"} '
                        f'{p["contestId"]}{p["index"]} '
                        f'- {p["name"]} '
                        f'({p["rating"]})'
                    )
            
            with col2:
                st.markdown("")
                st.markdown("")
                st.markdown("")
                st.metric("✔ Completed", f"{completed} / 5")

    except Exception as e:
        st.error("Invalid handle or API error")

