import streamlit as st
import pandas as pd
import altair as alt
import streamlit.components.v1 as components

st.set_page_config(layout="wide")

lady = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 120 220'%3E%3Ccircle cx='60' cy='38' r='22' fill='%233B2820'/%3E%3Ccircle cx='60' cy='20' r='10' fill='%233B2820'/%3E%3Ccircle cx='70' cy='22' r='4' fill='%23FF5D8F'/%3E%3Ccircle cx='60' cy='42' r='16' fill='%23FFE5D9'/%3E%3Ccircle cx='54' cy='41' r='2' fill='%23222'/%3E%3Ccircle cx='66' cy='41' r='2' fill='%23222'/%3E%3Cpath d='M56,48 Q60,52 64,48' stroke='%23E63946' stroke-width='1.5' fill='none'/%3E%3Cpath d='M36,64 L84,64 L92,195 L28,195 Z' fill='%23FFC2D1'/%3E%3Cpath d='M48,64 L60,82 L72,64' fill='none' stroke='%23FFF' stroke-width='4'/%3E%3Cpath d='M22,66 L38,66 L38,125 L22,125 Z' fill='%23FFB3C6'/%3E%3Cpath d='M82,66 L98,66 L98,125 L82,125 Z' fill='%23FFB3C6'/%3E%3Crect x='34' y='96' width='52' height='22' rx='3' fill='%23E63946'/%3E%3Cpath d='M52,107 L68,107' stroke='%23FFD166' stroke-width='3'/%3E%3Cellipse cx='48' cy='202' rx='8' ry='4' fill='%23333'/%3E%3Cellipse cx='72' cy='202' rx='8' ry='4' fill='%23333'/%3E%3C/svg%3E"
bell = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='220' height='150'%3E%3Cg transform='translate(20,0)'%3E%3Cline x1='30' y1='0' x2='30' y2='18' stroke='%23E63946' stroke-width='1.5'/%3E%3Cpath d='M12,42 Q12,18 30,18 Q48,18 48,42 Q48,54 42,58 L18,58 Q12,54 12,42 Z' fill='%23FF4D6D' fill-opacity='.65' stroke='%23D90429' stroke-width='1.5'/%3E%3Ccircle cx='30' cy='38' r='5' fill='%23FFF'/%3E%3Cline x1='30' y1='58' x2='30' y2='74' stroke='%23D90429'/%3E%3Crect x='22' y='74' width='16' height='46' fill='%23E63946'/%3E%3C/g%3E%3Cg transform='translate(125,0) scale(0.82)'%3E%3Cline x1='30' y1='0' x2='30' y2='18' stroke='%23E63946' stroke-width='1.5'/%3E%3Cpath d='M12,42 Q12,18 30,18 Q48,18 48,42 Q48,54 42,58 L18,58 Q12,54 12,42 Z' fill='%23FF4D6D' fill-opacity='.65' stroke='%23D90429' stroke-width='1.5'/%3E%3Ccircle cx='30' cy='38' r='5' fill='%23FFF'/%3E%3Cline x1='30' y1='58' x2='30' y2='74' stroke='%23D90429'/%3E%3Crect x='22' y='74' width='16' height='46' fill='%23E63946'/%3E%3C/g%3E%3C/svg%3E"
bg = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='360' height='360'%3E%3Ctext x='20' y='45' font-size='22'%3E👘%3C/text%3E%3Ctext x='185' y='35' fill='%23FFD166' font-size='14'%3E✦%3C/text%3E%3Ctext x='290' y='85' font-size='24'%3E👘%3C/text%3E%3Ctext x='95' y='145' fill='%23FF85A1' font-size='15'%3E✧%3C/text%3E%3Ctext x='45' y='265' font-size='22'%3E👘%3C/text%3E%3Ctext x='305' y='275' font-size='19'%3E👘%3C/text%3E%3Cg transform='translate(175,160) scale(0.55)'%3E%3Cpath d='M25,15 Q40,2 55,15 Q75,8 85,22 Q105,25 98,42 Q108,65 102,82 Q55,88 12,82 Q5,65 15,42 Q5,25 25,15Z' fill='%23B892D6' opacity='.85'/%3E%3Ccircle cx='42' cy='36' r='2.3' fill='%23222'/%3E%3Ccircle cx='68' cy='38' r='2.3' fill='%23222'/%3E%3Cpath d='M36,46 Q55,53 74,47' stroke='%23222' stroke-width='2' fill='none'/%3E%3C/g%3E%3C/svg%3E"

st.markdown(f'''<style>
@keyframes tw{{0%,100%{{background-position:0 0;opacity:.7}}50%{{background-position:45px 60px;opacity:1}}}}
@keyframes sway{{0%,100%{{transform:rotate(-3.5deg)}}50%{{transform:rotate(3.5deg)}}}}
@keyframes fadeOut{{0%,88%{{opacity:1;visibility:visible}}100%{{opacity:0;visibility:hidden}}}}
@keyframes spin{{0%{{transform:rotate(0deg)}}100%{{transform:rotate(360deg)}}}}
@keyframes bar{{0%{{width:0%}}100%{{width:100%}}}}
@keyframes walk{{0%{{right:-180px;opacity:0}}8%,92%{{opacity:.85}}100%{{right:105%;opacity:0}}}}
#ld{{position:fixed;inset:0;z-index:999999;background:radial-gradient(circle,#FFF 35%,#FFC2D1 100%);display:flex;flex-direction:column;align-items:center;justify-content:center;animation:fadeOut 5s ease-in-out forwards;pointer-events:none}}
.sp{{width:64px;height:64px;border:6px solid #FFE5EC;border-top-color:#FF5D8F;border-radius:50%;animation:spin 1s linear infinite;margin-bottom:18px}}
.pb{{width:260px;height:12px;background:#FFE5EC;border-radius:99px;overflow:hidden;margin-top:14px}}
.pf{{height:100%;background:linear-gradient(90deg,#FF85A1,#E63946);animation:bar 4.6s ease-out forwards}}
[data-testid="stMain"]::before{{content:"";position:fixed;top:-5px;left:-2%;width:104%;height:150px;pointer-events:none;z-index:2;background:url("{bell}") repeat-x top left;transform-origin:top center;animation:sway 3.2s ease-in-out infinite}}
[data-testid="stMain"]::after{{content:"";position:fixed;bottom:15px;right:-180px;width:150px;height:270px;pointer-events:none;z-index:1;background:url("{lady}") no-repeat center/contain;animation:walk 14s linear infinite}}
[data-testid="stAppViewContainer"]{{background:radial-gradient(circle,#FFF 50%,#FF85A1 100%)!important}}
[data-testid="stMain"]>div:first-child{{position:relative;max-width:100%!important;padding:4.5rem 3rem 5rem!important;min-height:100vh!important}}
[data-testid="stMain"]>div:first-child::before{{content:"";position:absolute;inset:0;pointer-events:none;background:url("{bg}");animation:tw 5s ease-in-out infinite}}
</style>
<div id="ld"><div class="sp"></div><div style="font-size:1.6rem;font-weight:800;color:#FF5D8F">👘 유카타 데이터 불러오는 중...</div><div class="pb"><div class="pf"></div></div></div>''', unsafe_allow_html=True)

st.markdown("### 👘 유카타 색상 비교 (2021년 vs 2025년)")
d1 = pd.DataFrame({"항목":["남색","검정","보라","핑크","하늘","파랑","빨강","흰색","초록"],"20대":[8,5,3,8,7,4,5,2,1],"30대":[12,7,6,6,5,5,4,2,2],"40대":[10,6,6,4,4,4,3,2,2],"50대":[7,4,4,2,2,2,2,1,1],"60대":[4,2,3,1,1,1,1,0,1]})
d3 = pd.DataFrame({"항목":["남색","검정","파랑","하늘","보라","흰색","초록","핑크","빨강"],"20대":[14,7,6,7,3,5,2,4,2],"30대":[18,8,7,6,5,4,3,2,1],"40대":[16,6,6,4,5,3,2,1,1],"50대":[11,4,4,2,3,1,1,0,0],"60대":[7,2,2,1,2,1,1,0,0]})
cs = ["20대","30대","40대","50대","60대"]
s = st.sidebar.multiselect("연령대 선택", cs, default=cs)

def chart(df, tit, cols):
    t = df.copy()
    t["합계"] = t[cols].sum(axis=1)
    t = t.sort_values("합계", ascending=False)
    ml = t.melt(["항목","합계"], cols, "연령대", "수치")
    mx = max(ml["수치"].max(), 1)
    b = alt.Chart(ml).encode(x=alt.X("수치:Q", scale=alt.Scale(domain=[0, mx])), y=alt.Y("항목:N", sort=t["항목"].tolist(), title=None), yOffset=alt.YOffset("연령대:N", sort=cols))
    tp = b.mark_bar(size=10, opacity=0.8, stroke="#fff", strokeDash=[3,2]).encode(color=alt.Color("연령대:N", scale=alt.Scale(domain=cols, range=["#FF9AA2","#FFDAC1","#B5EAD7","#C7CEEA","#E2F0CB"][:len(cols)])))
    return tp.properties(title=tit, height=480, background="transparent").interactive(), t

if s:
    c1, t1 = chart(d1, "2021년 색상", s)
    c2, t2 = chart(d3, "2025년 색상", s)
    a, b = st.columns(2)
    a.altair_chart(c1, use_container_width=True)
    b.altair_chart(c2, use_container_width=True)
    st.divider()
    st.markdown("### 📊 연도별 색상 데이터 비교")
    a, b = st.columns(2)
    a.dataframe(t1[["항목","합계"] + s], hide_index=True)
    b.dataframe(t2[["항목","합계"] + s], hide_index=True)

components.html("""<script>
const p = window.parent.document;
if (!p.getElementById('tos')) {
  const o = p.createElement('div');
  o.id = 'tos';
  o.style.cssText = 'position:fixed;inset:0;z-index:999998;background:rgba(255,240,245,.96);display:none;flex-direction:column;align-items:center;justify-content:center;font-family:sans-serif;overflow:hidden';
  o.innerHTML = `<div style="background:#FFF;border:4px solid #FF5D8F;border-radius:20px;padding:28px 34px;max-width:440px;width:90%;text-align:center;box-shadow:0 12px 30px rgba(255,93,143,.25);position:relative;z-index:2">
    <h2 style="color:#FF5D8F;margin:0 0 12px">👘 이용약관에 동의합니까?</h2>
    <table style="width:100%;border-collapse:collapse;font-size:13.5px;color:#444;margin-bottom:16px;text-align:left">
      <tr style="background:#FFE5EC"><th style="padding:8px;border:1px solid #FFB3C6">항목</th><th style="padding:8px;border:1px solid #FFB3C6">약관 내용</th></tr>
      <tr><td style="padding:8px;border:1px solid #FFB3C6;font-weight:bold">제1조</td><td style="padding:8px;border:1px solid #FFB3C6">본 대시보드는 2021·2025 유카타 색상 비교 데이터입니다.</td></tr>
      <tr><td style="padding:8px;border:1px solid #FFB3C6;font-weight:bold">제2조</td><td style="padding:8px;border:1px solid #FFB3C6">즐겁게 데이터를 탐색하고 인사이트를 확인합니다.</td></tr>
    </table>
    <p id="hint" style="color:#E63946;font-size:13px;font-weight:bold;margin:0 0 14px">데이터 창에 들어가려면 약관에 동의해 주세요!</p>
    <div style="display:flex;justify-content:center;gap:14px">
      <button id="yes" style="padding:10px 22px;border:none;border-radius:99px;background:#FF5D8F;color:#FFF;font-weight:800;font-size:15px;cursor:pointer;transition:transform .12s">동의한다</button>
      <button id="no" style="padding:10px 22px;border:2px solid #CCC;border-radius:99px;background:#F8F9FA;color:#555;font-weight:800;font-size:15px;cursor:pointer">동의 안 한다</button>
    </div>
  </div>`;
  p.body.appendChild(o);
  const yes = o.querySelector('#yes'), no = o.querySelector('#no'), hint = o.querySelector('#hint');
  let cnt = 0;

  function showAd() {
    const ad = p.createElement('div');
    ad.style.cssText = 'position:fixed;inset:0;z-index:1000050;background:radial-gradient(circle,#FFF0F5,#FFCCD5);display:flex;flex-direction:column;align-items:center;justify-content:center;font-family:sans-serif;text-align:center;padding:20px';
    ad.innerHTML = `<div style="background:#FFF;border:4px solid #E63946;border-radius:22px;padding:26px 32px;max-width:480px;width:92%;box-shadow:0 16px 36px rgba(230,57,70,.3)">
      <div style="display:inline-block;background:#E63946;color:#FFF;font-weight:800;font-size:12px;padding:4px 12px;border-radius:99px;margin-bottom:8px">📺 유카타 스페셜 광고 (<span id="sec">5</span>초)</div>
      <h2 style="color:#E63946;margin:4px 0 8px">⚠️ 동의 하셔야합니다!</h2>
      <p style="color:#555;font-size:13.5px;margin:0 0 14px">광고 시청 후 다시 오류 창을 닫아주세요 👀</p>
      <div style="background:#FFF8FA;border:2px dashed #FF85A1;border-radius:14px;padding:14px;text-align:left;font-size:13.5px;color:#333;line-height:1.7">
        <div><b>🎨 유카타 인기 색상 TOP 3:</b> 1위 남색(66) · 2위 검정(27) · 3위 파랑(25)</div>
        <div><b>🌸 인기 무늬 트렌드:</b> 2021년 화려한 큰 꽃무늬 → 2025년 잔잔한 나팔꽃·물결·전통 기하학 문양 인기!</div>
      </div>
    </div>`;
    p.body.appendChild(ad);
    let t = 5;
    const iv = setInterval(() => {
      t--;
      const s = ad.querySelector('#sec');
      if (s) s.innerText = t;
      if (t <= 0) { clearInterval(iv); ad.remove(); }
    }, 1000);
  }

  function startErrors() {
    o.innerHTML = '';
    const stacks = [{bx:11,by:20,count:6,trapIdx:-1},{bx:48,by:10,count:7,trapIdx:5}];
    let rem = 13;
    const warn = `<svg width="24" height="22" viewBox="0 0 24 22"><polygon points="12,1 23,21 1,21" fill="#FFD166" stroke="#D90429" stroke-width="1.5"/><text x="12" y="18" text-anchor="middle" font-size="13" font-weight="900" fill="#D90429">!</text></svg>`;
    stacks.forEach((st, si) => {
      for (let i = 0; i < st.count; i++) {
        setTimeout(() => {
          const w = p.createElement('div');
          const hasTrap = (i === st.trapIdx);
          w.style.cssText = `position:fixed;left:${st.bx+i*1.4}%;top:${st.by+i*2.6}%;z-index:${1000000+si*20+i};width:330px;background:#FFF0F5;border:3px solid #FF5D8F;border-radius:12px;box-shadow:0 8px 20px rgba(255,93,143,.3);font-family:sans-serif;overflow:hidden`;
          w.innerHTML = `<div style="background:linear-gradient(180deg,#FF85A1,#FF5D8F);color:#FFF;padding:6px 10px;display:flex;align-items:center;justify-content:space-between;font-weight:800;font-size:14px">${warn}<span>동의 오류</span>${warn}</div>
            <div style="padding:26px 16px 20px;text-align:center">
              <div style="color:#C9184A;font-size:15px;font-weight:700;margin-bottom:24px">ErrorCode:209209</div>
              <div style="display:flex;justify-content:center;gap:14px">
                <button class="cxl" style="min-width:96px;padding:7px 16px;background:linear-gradient(180deg,#FFF,#FFE5EC);border:2px solid #FF85A1;border-radius:8px;color:#C9184A;font-weight:800;font-size:13.5px;cursor:pointer">닫기</button>
                ${hasTrap ? '<button class="trp" style="min-width:104px;padding:7px 16px;background:linear-gradient(180deg,#FF758F,#E63946);border:2px solid #C9184A;border-radius:8px;color:#FFF;font-weight:800;font-size:13.5px;cursor:pointer">동의 안 함</button>' : ''}
              </div>
            </div>`;
          w.querySelector('.cxl').onclick = () => {
            w.remove(); rem--;
            if (rem <= 0) {
              o.innerHTML = `<div style="width:350px;background:#FFF0F5;border:3px solid #FF5D8F;border-radius:14px;box-shadow:0 14px 32px rgba(255,93,143,.35);overflow:hidden;text-align:center">
                <div style="background:linear-gradient(180deg,#FF85A1,#FF5D8F);color:#FFF;padding:8px 12px;font-weight:800;font-size:15px">👘 최종 동의 확인</div>
                <div style="padding:28px 20px 22px">
                  <div style="color:#C9184A;font-size:15px;font-weight:700;margin-bottom:22px">모든 오류 창을 닫았습니다! 동의하시겠습니까?</div>
                  <button id="fin" style="padding:10px 28px;background:linear-gradient(180deg,#FF85A1,#FF5D8F);border:none;border-radius:99px;color:#FFF;font-weight:800;font-size:15px;cursor:pointer;box-shadow:0 4px 12px rgba(255,93,143,.35)">동의 한다</button>
                </div>
              </div>`;
              o.querySelector('#fin').onclick = () => o.remove();
            }
          };
          if (hasTrap) w.querySelector('.trp').onclick = showAd;
          o.appendChild(w);
        }, (si * 6 + i) * 75);
      }
    });
  }

  yes.onmouseenter = () => {
    yes.style.transform = `translate(${(Math.random()-0.5)*340}px, ${(Math.random()-0.5)*240}px)`;
    hint.innerText = '어라? 동의한다 버튼이 도망갔어요! 😝';
  };
  no.onclick = () => {
    cnt++;
    hint.innerText = cnt < 5 ? `동의 안 한다 (${cnt}/5) — 위에서 버튼이 떨어집니다!` : '지금 떨어지는 초록색 [동의한다] 버튼을 눌러보세요! 👇';
    const b = p.createElement('button');
    b.innerText = '동의한다 👘';
    const isFinal = cnt >= 5;
    b.style.cssText = `position:fixed;top:-50px;left:${15+Math.random()*70}%;z-index:999999;padding:12px 24px;border:none;border-radius:99px;background:${isFinal?'#06D6A0':'#FF5D8F'};color:#FFF;font-weight:800;font-size:16px;cursor:pointer;box-shadow:0 6px 16px rgba(0,0,0,.2);transition:top ${isFinal?'3.2s':'1.4s'} ease-in`;
    o.appendChild(b);
    requestAnimationFrame(() => requestAnimationFrame(() => { b.style.top = isFinal ? '78%' : '110%'; }));
    if (isFinal) b.onclick = () => { b.remove(); startErrors(); };
    else setTimeout(() => b.remove(), 1600);
  };
  setTimeout(() => { o.style.display = 'flex'; }, 5000);
}
</script>""", height=0)
