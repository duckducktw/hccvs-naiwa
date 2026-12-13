import json, re, os

ROOT = '/home/user/Data/Dev/cf/hccvs-naiwa/index.html'
DP = '/home/user/Data/Dev/cf/hccvs-naiwa-vercel/'

s = open(ROOT, encoding='utf-8').read()

def R(a, b, cnt=1, target='src'):
    global s
    n = s.count(a)
    assert n >= 1, ('MISS: ' + a[:90])
    s = s.replace(a, b) if cnt == 0 else s.replace(a, b, cnt)

# ---------- 基本資料 ----------
R('<title>國立竹北高級中學（非官方奶龍風重製）</title>', '<title>國立新竹高級商業職業學校（非官方奶龍風重製）</title>')
R('<b>國立竹北高級中學</b><small>奶龍大學 · 竹北分校（重生版）</small>',
  '<b>國立新竹高級商業職業學校</b><small>奶龍大學 · 新商分校（重生版）</small>')
R('重生回到國三那年，<br>我含淚填下了竹北', '重生回到國三那年，<br>我含淚填下了新商')
R('前世我錯過了竹北，<em>這一世，我要親手算出我的未來</em>',
  '前世我錯過了新商，<em>這一世，我要親手結算出我的未來</em>')

# ---------- 網域與外連 ----------
s = s.replace('https://www.cphs.nycu.edu.tw', 'https://www.hccvs.hc.edu.tw')
R("/ischool/publish_page/144/", "/english?cid=8592", 0)          # English 頁
R('href="https://www.hccvs.hc.edu.tw/ischool/publish_page/3" target="_blank" rel="noopener">入學資訊',
  'href="https://www.hccvs.hc.edu.tw/ischool/publish_page/213/" target="_blank" rel="noopener">入學資訊', 0)
R('href="https://www.hccvs.hc.edu.tw/home?cid=2776" target="_blank" rel="noopener">行事曆',
  'href="https://www.hccvs.hc.edu.tw/ischool/widget/main_menu/show.php?id=1632" target="_blank" rel="noopener">行事曆', 0)
R('href="https://www.facebook.com/cpshsFB"', 'href="https://www.facebook.com/hccvs.hccvs"', 0)

# ---------- 統計數字 ----------
R('<b>10</b><span>教學單位</span><small>十個科別排排站，奶龍看到眼花</small>',
  '<b>6</b><span>教學單位</span><small>六個科別排排站，奶龍數到第四個就放棄</small>')
R('<b>12</b><span>行政單位</span><small>十二位長老鎮守竹北，蓋章蓋到手斷</small>',
  '<b>11</b><span>行政單位</span><small>十一位長老鎮守新商，蓋章蓋到手斷</small>')
R('<b id="st-age">34</b><span>週年</span><small>民國81年創校，奶龍那年還沒出生</small>',
  '<b id="st-age">86</b><span>週年</span><small>民國29年創校，奶龍的曾祖父都還沒出生</small>')
R("ya.textContent=String(new Date().getFullYear()-1992)", "ya.textContent=String(new Date().getFullYear()-1940)")

# ---------- 頁尾 ----------
R('<h5>國立竹北高級中學</h5><p style="margin:0;font-size:14px;line-height:1.9">30252 新竹縣竹北市中央路3號<br>電話：(03)5517330',
  '<h5>國立新竹高級商業職業學校</h5><p style="margin:0;font-size:14px;line-height:1.9">300193 新竹市學府路128號<br>電話：(03)5722150')

# ---------- 選單資料 ----------
def replace_line(start_marker, new_line, end_marker='\n'):
    global s
    i = s.index(start_marker)
    j = s.index(end_marker, i)
    s = s[:i] + new_line + s[j:]

replace_line('const ADMIN=[', "const ADMIN=[L('校長室',P+'3/?cid=7855'),L('教務處',P+'18'),L('學務處',P+'4'),L('總務處',P+'11'),L('實習處',P+'12'),L('輔導室',P+'13'),L('圖書館',P+'28'),L('人事室',P+'15'),L('主計室',P+'17'),L('教官室',P+'8'),L('進修部',P+'14')];")
replace_line('const TEACH=[', "const TEACH=[L('綜合高中',P+'21'),L('國際貿易科',P+'19'),L('資料處理科',P+'29'),L('商業經營科',P+'268'),L('應用英語科',P+'20'),L('實用技能學程',P+'22')];")
replace_line('const OTHER=[', "const OTHER=[L('家長會',P+'23'),L('教師會',P+'24'),L('校友會',P+'25'),L('空中進修學院','https://hc.nutc.edu.tw/'),L('新生專區',P+'213'),L('新商校史',P+'3/?cid=10189')];")
i = s.index('const QUICK=[')
j = s.index('\n', s.index("['課程計畫書'"))
s = s[:i] + """const QUICK=[
 ['行事曆',H+'/ischool/widget/main_menu/show.php?id=1632','/img/nl0.webp?v=2','校園重要日程'],
 ['新生專區',P+'213/','/img/nl1.webp?v=2','入學與報到'],
 ['升學資訊',H+'/home?cid=8216','/img/nl2.webp?v=2','升學管道與榜單'],
 ['成績查詢',  'https://hccvs-hc.k12ea.gov.tw/SCH_UI/','/img/nl3.webp?v=2','日校成績系統'],
 ['學習歷程',P+'18/?cid=7694','/img/nl4.webp?v=2','學習歷程平台'],
 ['學生手冊',P+'8/?cc=1&pid=315&uid=WID_8_1_56faa2eb7fc57895c5ef39795a3de2335aa51b80','/img/nl5.webp?v=2','校規與須知'],
 ['場地借用',H+'/home?cid=8243','/img/nl6.webp?v=2','限校內預約'],
 ['技能檢定',H+'/ischool/public/news_view/show.php?nid=26126','/img/nl7.webp?v=2','115-1 日程表']];""" + s[j:]
i = s.index('const LINKS=[')
j = s.index('const FTABS=[')
s = s[:i] + """const LINKS=[
 ['學生系統',[L('日校成績查詢系統','https://hccvs-hc.k12ea.gov.tw/SCH_UI/'),L('學習歷程檔案平台',P+'18/?cid=7694'),L('學生手冊',P+'8/?cc=1&pid=315&uid=WID_8_1_56faa2eb7fc57895c5ef39795a3de2335aa51b80'),L('教育體系單一簽入','https://www.sso.edu.tw/home?2'),L('教育部雲端電子信箱','https://mail.edu.tw/edumail.html')]],
 ['校務服務',[L('場地借用預約（限校內）',H+'/home?cid=8243'),L('校園行事曆',H+'/ischool/widget/main_menu/show.php?id=1632'),L('教室平面圖','https://drive.google.com/drive/folders/1Sy8zdzy1UiB4jVQ02tdeo3RIrQIy-ivh'),L('進修部成績查詢','https://portal.k12.ntut.edu.tw/Ldap_login/'),L('優質化網站',P+'31/'),L('師生多媒體獲獎作品','https://hccvs.my.canva.site/stuworks/')]],
 ['校園宣導',[L('性別平等教育網','https://www.gender.edu.tw/'),L('友善校園學生事務與輔導工作資訊網','https://friendlycampus.k12ea.gov.tw/Portal'),L('人權兩公約宣導','https://www.humanrights.moj.gov.tw/'),L('品德教育資源網','https://ce.naer.edu.tw/')]],
 ['政府與其他資訊',[L('教育部','https://www.edu.tw/'),L('國民及學前教育署','https://www.k12ea.gov.tw/ap/index.aspx'),L('新竹市政府','https://www.hccg.gov.tw/'),L('全國法規資料庫','https://law.moj.gov.tw/index.aspx'),L('我的E政府','https://www.gov.tw/'),L('技專校院入學測驗中心',H+'/home?cid=8247')]]];
""" + s[j:]
replace_line('const FTABS=[', "const FTABS=[['獎學金','WID_0_2_e7ff84ebe47fbdf9dc869c3e91cae2f84f6e2ecc'],['榮譽榜','WID_0_2_43142217973dbf9adfa7d3e4d69d4e6064542433'],['競賽資訊','WID_0_2_7af3cd1a6158e5948a086c8d67a2f73db62a2776'],['消息公佈欄','WID_0_2_53efb04eea75963e230f0fb0aeffe08107b41772']];")
replace_line('const NTABS=[', "const NTABS=[['消息公佈欄','WID_0_2_53efb04eea75963e230f0fb0aeffe08107b41772'],['榮譽榜','WID_0_2_43142217973dbf9adfa7d3e4d69d4e6064542433'],['競賽資訊','WID_0_2_7af3cd1a6158e5948a086c8d67a2f73db62a2776'],['獎學金','WID_0_2_e7ff84ebe47fbdf9dc869c3e91cae2f84f6e2ecc']];")

# ---------- 奶龍語錄：商校梗（原始碼裡有的那幾句）----------
R("'數學考卷的紅筆，是我前世的愛人'", "'會計分錄的紅筆，是我前世的愛人'")
R("'我不懂三角函數，但我懂你'", "'我不懂資產負債表，但我懂你'")
R("'學測倒數？奶龍只會倒立'", "'統測倒數？奶龍只會倒立'")
R("'恭喜你，刷到了竹北奶龍，八十年才出一次'", "'恭喜你，刷到了新商奶龍，八十年才出一次'")

s = s.replace('竹北', '新商')
s = s.replace('cphs-naiwa-ok', 'hccvs-naiwa-ok')
assert '竹北' not in s and 'cphs' not in s.lower()
open(ROOT, 'w', encoding='utf-8').write(s)
print('source ok', len(s))
