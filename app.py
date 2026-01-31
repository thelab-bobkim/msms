
import streamlit as st

import pandas as pd

import json, os

import numpy as np



DB = "mms_db.json"

st.set_page_config(layout="wide", page_title="MMS 2026")



# 사이드바 설정

st.markdown("<style>[data-testid='stSidebar'] { min-width: 500px; }</style>", unsafe_allow_html=True)



if os.path.exists(DB):

    with open(DB, "r", encoding="utf-8") as f: db_data = json.load(f)

else:

    db_data = {"projects": {}}



with st.sidebar:

    st.title("Project Portfolio")

    sel_id = None

    if db_data.get("projects"):

        p_df = pd.DataFrame([{"ID": k, "Client": v.get("cl", "-"), "Project": v.get("name", "No Name")} for k, v in db_data["projects"].items()])

        res = st.dataframe(p_df, on_select="rerun", selection_mode="single-row", hide_index=True, use_container_width=True, height=800)

        if res.selection.rows:

            sel_id = p_df.iloc[res.selection.rows[0]]["ID"]


if sel_id:

    p = db_data["projects"][sel_id]

    st.header(f"Analysis: {p.get('name')}")

    

    cols = [f"{i}M" for i in range(1, 13)]

    sv = float(p.get("sales_final", [0.0])[0])

    s_vals = [sv] * 12

    t_p, p_rows, p_idx = np.zeros(12), [], []

    

    for pur in p.get("purchases", []):

        is_b = pur.get('is_b', False)

        pv = float(pur.get('m_final', [0.0])[0])

        mv = [pv] * 12

        if not is_b: t_p += np.array(mv)

        p_rows.append(mv)

        p_idx.append(f"{'[B] ' if is_b else ''}{pur.get('v')} ({pur.get('i')})")

    

    prof = np.array(s_vals) - t_p

    mgn = (prof.sum()/sum(s_vals)*100) if sum(s_vals)>0 else 0



    st.write("### Annual Summary")

    c1, c2, c3 = st.columns(3)

    c1.metric("ANNUAL REVENUE", f"{sum(s_vals):,.0f}")

    c2.metric("ANNUAL COST (Pure)", f"{t_p.sum():,.0f}")

    c3.metric(f"NET PROFIT ({mgn:.1f}%)", f"{prof.sum():,.0f}")


    st.write("---")

    st.subheader("1. Monthly Revenue Details")

    st.dataframe(pd.DataFrame([s_vals], columns=cols, index=["Revenue"]).style.format("{:,.0f}"), use_container_width=True)

    

    st.subheader("2. Monthly Cost Details")

    if p_rows:

        st.dataframe(pd.DataFrame(p_rows, columns=cols, index=p_idx).style.format("{:,.0f}"), use_container_width=True)

    

    st.subheader("3. Monthly Net Profit Analysis")

    st.dataframe(pd.DataFrame([list(prof)], columns=cols, index=["Net Profit"]).style.format("{:,.0f}").applymap(lambda x: 'color:red' if x < 0 else 'color:blue'), use_container_width=True)


    st.write("---")

    st.subheader("Quarterly Summary")

    q_vals = [prof[0:3].sum(), prof[3:6].sum(), prof[6:9].sum(), prof[9:12].sum()]

    qc1, qc2, qc3, qc4, qc5 = st.columns(5)

    qc1.metric("1Q Total", f"{q_vals[0]:,.0f}")

    qc2.metric("2Q Total", f"{q_vals[1]:,.0f}")

    qc3.metric("3Q Total", f"{q_vals[2]:,.0f}")

    qc4.metric("4Q Total", f"{q_vals[3]:,.0f}")

    qc5.metric("Annual Total", f"{prof.sum():,.0f}")



    with st.expander("Management Console"):

        ns = st.number_input("Monthly Sales Amt", value=sv)

        up = []

        for i, pur in enumerate(p.get("purchases", [])):

            col1, col2, col3, col4 = st.columns([2, 2, 1, 1])

            vn = col1.text_input("Vendor", pur.get('v'), key=f"v{i}")

            vi = col2.text_input("Item", pur.get('i'), key=f"i{i}")

            vp = col3.number_input("Cost", float(pur.get('m_final',[0])[0]), key=f"p{i}")

            isb = col4.checkbox("Bundle", value=pur.get('is_b', False), key=f"b{i}")

            up.append({"v": vn, "i": vi, "m_final": [vp]*12, "is_b": isb})

        if st.button("Apply and Save Changes"):

            p.update({"sales_final": [ns]*12, "purchases": up})

            json.dump(db_data, open(DB, "w", encoding="utf-8"), indent=4, ensure_ascii=False)

            st.success("Saved Successfully!"); st.rerun()

else:

    st.info("Select a project from the left sidebar.")

