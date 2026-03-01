import streamlit as st
import json
import random
import os

# ファイルの設定
QUESTIONS_FILE = "questions.json"
WEAK_QUESTIONS_FILE = "weak_questions.json"

def save_json(data, filename):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

def load_json(filename):
    if os.path.exists(filename):
        with open(filename, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

st.set_page_config(page_title="宅建合格アプリ")
st.title("🏠 宅建 過去問学習アプリ")

with st.sidebar:
    st.header("メニュー")
    mode = st.radio("出題モード：", ["全問題から", "苦手リストのみ"])
    if st.button("問題をセット"):
        sample = [
            {"id": 1, "question": "【民法】虚偽表示の効力は？", "choices": ["1. 有効", "2. 無効"], "answer": "2. 無効", "explanation": "94条1項によります。"},
            {"id": 2, "question": "【業法】免許の有効期間は？", "choices": ["1. 3年", "2. 5年"], "answer": "2. 5年", "explanation": "5年です。"}
        ]
        save_json(sample, QUESTIONS_FILE)
        st.success("セット完了！")
        st.rerun()

questions = load_json(QUESTIONS_FILE)
weak_questions = load_json(WEAK_QUESTIONS_FILE)
active_questions = weak_questions if mode == "苦手リストのみ" else questions

if not active_questions:
    st.info("左のボタンで問題をセットしてください。")
else:
    if 'current_q' not in st.session_state or st.session_state.get('last_mode') != mode:
        st.session_state.current_q = random.choice(active_questions)
        st.session_state.last_mode = mode

    q = st.session_state.current_q
    st.subheader(f"問題 (ID: {q['id']})")
    st.write(q['question'])
    
    ans = st.radio("答え：", q['choices'], key=f"q_{q['id']}")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("回答する"):
            if ans == q['answer']:
                st.success("正解！")
            else:
                st.error(f"正解は: {q['answer']}")
            st.write(f"解説: {q['explanation']}")
            
    with col2:
        is_weak = any(wq['id'] == q['id'] for wq in weak_questions)
        if is_weak:
            if st.button("⭐ 苦手から外す"):
                weak_questions = [wq for wq in weak_questions if wq['id'] != q['id']]
                save_json(weak_questions, WEAK_QUESTIONS_FILE)
                st.rerun()
        else:
            if st.button("📁 苦手に追加"):
                weak_questions.append(q)
                save_json(weak_questions, WEAK_QUESTIONS_FILE)
                st.rerun()

    if st.button("次の問題へ"):
        st.session_state.current_q = random.choice(active_questions)
        st.rerun()

st.sidebar.write(f"苦手登録: {len(weak_questions)} 件")