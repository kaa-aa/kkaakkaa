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
    const stacks = [
      {bx: 11, by: 20, count: 6, trapIdx: -1},
      {bx: 48, by: 10, count: 7, trapIdx: 5}
    ];
    let rem = 13;
    const warn = `<svg width="24" height="22" viewBox="0 0 24 22"><polygon points="12,1 23,21 1,21" fill="#D97736" stroke="#8C4A27" stroke-width="1.5"/><text x="12" y="18" text-anchor="middle" font-size="13" font-weight="900" fill="#2B1B12">!</text></svg>`;
    stacks.forEach((st, si) => {
      for (let i = 0; i < st.count; i++) {
        setTimeout(() => {
          const w = p.createElement('div');
          const hasTrap = (i === st.trapIdx);
          const lx = st.bx + i * 1.4, ty = st.by + i * 2.6;
          w.style.cssText = `position:fixed;left:${lx}%;top:${ty}%;z-index:${1000000 + si*20 + i};width:330px;background:#EBE7DF;border:3px solid #2A4B8D;border-radius:8px;box-shadow:0 8px 20px rgba(0,0,0,.35);font-family:sans-serif;overflow:hidden`;
          w.innerHTML = `<div style="background:linear-gradient(180deg,#3B66B8,#1E3C78);color:#FFF;padding:6px 10px;display:flex;align-items:center;justify-content:space-between;font-weight:800;font-size:14px">
              ${warn}<span>동의 오류</span>${warn}
            </div>
            <div style="padding:26px 16px 20px;text-align:center">
              <div style="color:#222;font-size:14px;font-weight:600;margin-bottom:24px">ErrorCode:Kiai Ga Tarinai</div>
              <div style="display:flex;justify-content:center;gap:14px">
                <button class="cxl" style="min-width:96px;padding:7px 16px;background:linear-gradient(180deg,#FFF,#DFDCD6);border:2px solid #7A7A7A;border-radius:6px;color:#222;font-weight:700;font-size:13.5px;cursor:pointer;box-shadow:inset 0 1px 0 #FFF">닫기</button>
                ${hasTrap ? '<button class="trp" style="min-width:104px;padding:7px 16px;background:linear-gradient(180deg,#FFE8EC,#F5B8C4);border:2px solid #C85A6E;border-radius:6px;color:#222;font-weight:800;font-size:13.5px;cursor:pointer">동의 안 함</button>' : ''}
              </div>
            </div>`;
          w.querySelector('.cxl').onclick = () => {
            w.remove();
            rem--;
            if (rem <= 0) {
              o.innerHTML = `<div style="width:350px;background:#EBE7DF;border:3px solid #2A4B8D;border-radius:10px;box-shadow:0 14px 32px rgba(0,0,0,.35);overflow:hidden;text-align:center">
                <div style="background:linear-gradient(180deg,#3B66B8,#1E3C78);color:#FFF;padding:8px 12px;font-weight:800;font-size:15px">👘 최종 동의 확인</div>
                <div style="padding:28px 20px 22px">
                  <div style="color:#222;font-size:15px;font-weight:700;margin-bottom:22px">모든 오류 창을 닫았습니다! 동의하시겠습니까?</div>
                  <button id="fin" style="padding:10px 28px;background:linear-gradient(180deg,#FFF,#DFDCD6);border:2px solid #2A4B8D;border-radius:8px;color:#1E3C78;font-weight:800;font-size:15px;cursor:pointer">동의 한다</button>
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
    const rx = (Math.random() - 0.5) * 340, ry = (Math.random() - 0.5) * 240;
    yes.style.transform = `translate(${rx}px, ${ry}px)`;
    hint.innerText = '어라? 동의한다 버튼이 도망갔어요! 😝';
  };
  no.onclick = () => {
    cnt++;
    hint.innerText = cnt < 5 ? `동의 안 한다 (${cnt}/5) — 위에서 버튼이 떨어집니다!` : '지금 떨어지는 초록색 [동의한다] 버튼을 눌러보세요! 👇';
    const b = p.createElement('button');
    b.innerText = '동의한다 👘';
    const left = 15 + Math.random() * 70;
    const isFinal = cnt >= 5;
    b.style.cssText = `position:fixed;top:-50px;left:${left}%;z-index:999999;padding:12px 24px;border:none;border-radius:99px;background:${isFinal?'#06D6A0':'#FF5D8F'};color:#FFF;font-weight:800;font-size:16px;cursor:pointer;box-shadow:0 6px 16px rgba(0,0,0,.2);transition:top ${isFinal?'3.2s':'1.4s'} ease-in`;
    o.appendChild(b);
    requestAnimationFrame(() => requestAnimationFrame(() => { b.style.top = isFinal ? '78%' : '110%'; }));
    if (isFinal) {
      b.onclick = () => { b.remove(); startErrors(); };
    } else {
      setTimeout(() => b.remove(), 1600);
    }
  };
  setTimeout(() => { o.style.display = 'flex'; }, 5000);
}
</script>""", height=0)
