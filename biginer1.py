import streamlit as st
import numpy as np
import pandas as pd
from scipy import stats
import plotly.express as px
from statsmodels.stats.multicomp import pairwise_tukeyhsd

# ==========================================
# ページ設定とタイトル
# ==========================================
st.set_page_config(page_title="超やさしい統計入門", layout="wide")

st.title("🔰 超新人向け！直感でわかる統計入門")
st.markdown("""
「統計って難しそう…」という方のためのアプリです。  
ここでは難しい数式は一切使いません！**「データを比較して、確かな差があると言えるか？」**を直感的に学びましょう。
""")

# タブの作成
tab1, tab2, tab3 = st.tabs(["⚔️ t検定 (2つの比較)", "🏟️ 分散分析＆Tukey (3つ以上の比較)", "📖 超やさしい用語集"])

# ==========================================
# タブ1: t検定 (1対1の勝負)
# ==========================================
with tab1:
    st.header("⚔️ t検定：「2つ」のグループの勝負！")
    st.markdown("**【いつ使うの？】** 「いつもの肥料」と「新しい肥料」など、**2つのグループ**を比べたいとき。")
    
    st.info("👇 スライダーを動かして、「新しい肥料」が本当に優れているか判定してみましょう！")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.subheader("🛠️ 実験の設定")
        mean_a = st.slider("いつもの肥料のパワー (平均収量)", 50, 150, 100, step=10)
        mean_b = st.slider("新しい肥料のパワー (平均収量)", 50, 150, 110, step=10)
        st.markdown("---")
        std_dev = st.slider("データのバラツキ具合 (※大きいほど判定が難しくなる)", 10, 50, 20, step=5, key="std1")
        n_samples = st.slider("調査する株数 (※多いほど正確になる)", 3, 50, 10, key="n1")
        
    with col2:
        # データ生成
        data_a = np.random.normal(mean_a, std_dev, n_samples)
        data_b = np.random.normal(mean_b, std_dev, n_samples)
        
        df_t = pd.DataFrame({
            "肥料の種類": ["いつもの肥料"] * n_samples + ["新しい肥料"] * n_samples,
            "収量": np.concatenate([data_a, data_b])
        })
        
        # グラフ表示
        fig_t = px.box(df_t, x="肥料の種類", y="収量", color="肥料の種類", points="all", title="収量のばらつき（箱ひげ図と全データ）")
        fig_t.update_yaxes(range=[0, 200])
        st.plotly_chart(fig_t, use_container_width=True)
        
        # t検定実行
        t_stat, p_value_t = stats.ttest_ind(data_a, data_b, equal_var=False)
        
        st.subheader("⚖️ 勝負の判定（コンピューターの結論）")
        
        if p_value_t < 0.05:
            st.success(f"🎉 **【確かな差あり！】** 新しい肥料といつもの肥料には、はっきりとした違いがあります！ (p値: {p_value_t:.3f})")
        else:
            st.warning(f"🤔 **【たまたまかも…】** グラフで見ると差があるように見えても、データのバラツキを考えると「確かな差がある」とは言いきれません。(p値: {p_value_t:.3f})")

# ==========================================
# タブ2: 分散分析 & Tukey検定 (3つ以上の勝負)
# ==========================================
with tab2:
    st.header("🏟️ 分散分析 ＆ Tukey検定：「3つ以上」のグループの勝負！")
    st.markdown("**【いつ使うの？】** 品種A、品種B、品種Cなど、**3つ以上のグループ**を比べたいとき。")
    st.error("**⚠️ 注意：** 3つ以上あるとき、いきなり「AとB」「BとC」と1対1の勝負(t検定)を繰り返すのは**統計のルール違反(ズル)**です！まずは全体戦(分散分析)から始めます。")
    
    col3, col4 = st.columns([1, 2])
    
    with col3:
        st.subheader("🛠️ 実験の設定")
        mean_c = st.slider("品種A のパワー", 50, 150, 90, step=10)
        mean_d = st.slider("品種B のパワー", 50, 150, 100, step=10)
        mean_e = st.slider("品種C のパワー", 50, 150, 120, step=10)
        st.markdown("---")
        std_dev_f = st.slider("データのバラツキ具合", 10, 50, 20, step=5, key="std2")
        n_samples_f = st.slider("調査する株数", 3, 50, 10, key="n2")

    with col4:
        # データ生成
        data_c = np.random.normal(mean_c, std_dev_f, n_samples_f)
        data_d = np.random.normal(mean_d, std_dev_f, n_samples_f)
        data_e = np.random.normal(mean_e, std_dev_f, n_samples_f)
        
        df_f = pd.DataFrame({
            "品種": ["品種A"] * n_samples_f + ["品種B"] * n_samples_f + ["品種C"] * n_samples_f,
            "収量": np.concatenate([data_c, data_d, data_e])
        })
        
        # グラフ表示
        fig_f = px.box(df_f, x="品種", y="収量", color="品種", points="all", title="品種ごとの収量のばらつき")
        fig_f.update_yaxes(range=[0, 200])
        st.plotly_chart(fig_f, use_container_width=True)
        
        # 分散分析(全体戦)の実行
        f_stat, p_value_f = stats.f_oneway(data_c, data_d, data_e)
        
        st.subheader("⚖️ STEP1: 全体戦の判定（分散分析）")
        st.markdown("まずは「全体として、どこかに明らかな違いはあるかな？」を調べます。")
        
        if p_value_f < 0.05:
            st.success(f"🎊 **【どこかに差がある！】** 品種A, B, Cの間に、確かな違いが認められました！ (p値: {p_value_f:.3f})")
            
            st.markdown("---")
            st.subheader("🔍 STEP2: 総当たり戦の判定（Tukey検定）")
            st.markdown("全体戦で「差がある」とわかったので、**「具体的にどれとどれが違うの？」**を総当たりで調べます。")
            
            tukey = pairwise_tukeyhsd(endog=df_f['収量'], groups=df_f['品種'], alpha=0.05)
            tukey_df = pd.DataFrame(data=tukey._results_table.data[1:], columns=tukey._results_table.data[0])
            tukey_df['reject'] = tukey_df['reject'].map({True: '🟢 確かな差あり', False: '❌ 差があるとは言えない'})
            tukey_df = tukey_df.rename(columns={'group1': '品種X', 'group2': '品種Y', 'reject': '勝負の判定'})
            
            st.table(tukey_df[['品種X', '品種Y', '勝負の判定']])
            st.info("☝️ このように、分散分析のあとにTukey検定を行うのが、3つ以上のグループを比べる際の正しいステップです。")
            
        else:
            st.warning(f"🤷‍♂️ **【全体的に差なし】** 全体を通してみると、どれも「たまたまのバラツキ」の範囲内で、確かな違いがあるとは言えません。(p値: {p_value_f:.3f})")
            st.write("※全体で差がないので、STEP2（総当たり戦）は行いません。")

# ==========================================
# タブ3: 超やさしい用語集
# ==========================================
with tab3:
    st.header("📖 超やさしい！統計用語集")
    
    st.markdown("### ❓ 「p値（ピーち）」って何？")
    st.info("""
    一言でいうと**「その結果が、たまたま偶然起きた確率」**です。
    * **p値が 0.05 より小さい**：偶然起きる確率は5%未満。つまり「たまたまじゃない！**確かな差がある！**」と判定します。
    * **p値が 0.05 より大きい**：偶然でも起きうるレベル。「たまたまのばらつきかもしれない（**差があるとは言いきれない**）」と判定します。
    """)

    st.markdown("### ❓ 使い分けのまとめ")
    colA, colB = st.columns(2)
    with colA:
        st.success("**2つのグループ** を比べるとき")
        st.write("👉 **t検定** を使う！")
    with colB:
        st.warning("**3つ以上のグループ** を比べるとき")
        st.write("👉 **分散分析** で全体を見てから、**Tukey検定** で総当たり戦をする！")

    st.markdown("---")
    st.markdown("### 📊 箱ひげ図（Box plot）の見方")
    st.markdown("グラフに出てくる「箱」と「ひげ」には意味があります。")
    
    st.image("https://upload.wikimedia.org/wikipedia/commons/1/1a/Boxplot_vs_PDF.svg", width=400, caption="箱ひげ図のイメージ (Wikipediaより)")
    
    st.info("""
    * **箱の真ん中の線**：データの真ん中の値（中央値）です。平均値に近いイメージでOKです。
    * **箱の大きさ**：データ全体の**真ん中50%**がこの箱に入っています。**箱が縦に長いほど、ばらつきが大きい**という意味です。
    * **上下の線（ひげ）**：データの全体の広がりを表します。
    * **横の点々**：このアプリでは、分かりやすくするために**実際のデータ1つ1つ**を点の集まりとして表示しています。
    """)