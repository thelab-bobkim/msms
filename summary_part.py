
    # 2. Render HTML Summary (Fixed)

    st.markdown(f"""

    <div style="display: flex; gap: 15px; margin: 20px 0 30px 0;">

        <div style="flex: 1; background: white; border: 2px solid #cbd5e1; border-radius: 12px; padding: 18px; text-align: center; box-shadow: 0 4px 6px rgba(0,0,0,0.05);">

            <div style="font-size: 15px; font-weight: 700; color: #475569;">ANNUAL REVENUE</div>

            <div style="font-size: 32px; font-weight: 900; color: #1e40af; margin-top: 5px;">{sum(s_vals):,.0f}</div>

        </div>

        <div style="flex: 1; background: white; border: 2px solid #cbd5e1; border-radius: 12px; padding: 18px; text-align: center; box-shadow: 0 4px 6px rgba(0,0,0,0.05);">

            <div style="font-size: 15px; font-weight: 700; color: #475569;">ANNUAL COST (Pure)</div>

            <div style="font-size: 32px; font-weight: 900; color: #334155; margin-top: 5px;">{t_p_arr.sum():,.0f}</div>

        </div>

        <div style="flex: 1; background: white; border: 2px solid {'#10b981' if prof_arr.sum() >= 0 else '#ef4444'}; border-radius: 12px; padding: 18px; text-align: center; box-shadow: 0 4px 6px rgba(0,0,0,0.05);">

            <div style="font-size: 15px; font-weight: 700; color: #475569;">NET PROFIT ({mgn:.1f}%)</div>

            <div style="font-size: 32px; font-weight: 900; color: {'#10b981' if prof_arr.sum() >= 0 else '#ef4444'}; margin-top: 5px;">{prof_arr.sum():,.0f}</div>

        </div>

    </div>

    """, unsafe_allow_html=True)

