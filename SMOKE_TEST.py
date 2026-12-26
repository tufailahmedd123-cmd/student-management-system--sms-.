from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
from playwright.sync_api import sync_playwright
import json, os, argparse
ap=argparse.ArgumentParser();ap.add_argument('source',help='Directory containing index.html, script.js and style.css');ap.add_argument('--output',default='sms-review-artifacts');ap.add_argument('--chart-js',required=True,help='Local Chart.js 4.4.7 UMD bundle');ap.add_argument('--font-awesome-dir',required=True,help='Font Awesome 6.6.0 cache with css/all.min.css and webfonts/');ap.add_argument('--chromium',default=None,help='Optional Chromium executable path; otherwise Playwright installed Chromium');args=ap.parse_args();root=Path(args.source).resolve();out=Path(args.output).resolve();out.mkdir(parents=True,exist_ok=True)
server=ThreadingHTTPServer(('127.0.0.1',0),partial(SimpleHTTPRequestHandler,directory=str(root)))
Thread(target=server.serve_forever,daemon=True).start();origin=f'http://127.0.0.1:{server.server_port}'
photo='data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20width=%2250%22%20height=%2250%22%3E%3Crect%20width=%2250%22%20height=%2250%22%20fill=%22%2394a3b8%22/%3E%3C/svg%3E'
common=dict(fatherName='Sample Guardian',gender='Other',dob='2005-01-01',cnic='00000-0000000-0',phone='00000000000',email='student@example.test',address='Fictional record',photo=photo,dept='BSIT',**{'class':'Demo Class 4A'},semester='Semester 4',session='2026',admissionDate='2025-01-01',status='Active')
students=[dict(common,id=f'DEMO-{i:03}',name=f'Demo Student {i}',email=f'demo{i}@example.test') for i in range(1,5)]
seed={'STUDENTS':students,'TEACHERS':[],'DEPARTMENTS':[{'id':'BSIT','name':'Information Technology (Demo)','head':'Demo Faculty','desc':'Synthetic learning data'}],'CLASSES':[{'id':'DEMO-4A','name':'Demo Class 4A','dept':'BSIT','semester':'Semester 4','session':'2026','teacher':'Demo Faculty'}],'EXAMS':[],'RESULTS':[],'FEES':[],'TIMETABLE':[],'ATTENDANCE':[],'NOTIFICATIONS':[]}
checks=[];errors=[]
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path=args.chromium,headless=True,args=['--no-sandbox'])
 ctx=browser.new_context(viewport={'width':1440,'height':960},accept_downloads=True,locale='en-US')
 ctx.add_init_script("const seed="+json.dumps(seed)+";if(!localStorage.getItem('SMS_REVIEW_SEEDED')){for(const [k,v] of Object.entries(seed))localStorage.setItem('SMS_'+k,JSON.stringify(v));localStorage.setItem('SMS_REVIEW_SEEDED','1')}")
 def route(r):
  u=r.request.url
  if u.startswith(origin+'/') or u.startswith('data:'):r.continue_()
  elif 'chart.js@4.4.7/dist/chart.umd.min.js' in u:r.fulfill(path=args.chart_js,content_type='application/javascript')
  elif u.startswith('https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.6.0/'):
   rel=u.split('/6.6.0/',1)[1].split('?',1)[0];asset=Path(args.font_awesome_dir)/rel
   if asset.is_file():r.fulfill(path=str(asset),content_type='text/css' if rel.endswith('.css') else 'font/woff2')
   else:r.abort()
  elif u.startswith('https://images.unsplash.com/'):
   r.fulfill(body='<svg xmlns="http://www.w3.org/2000/svg" width="50" height="50"><rect width="50" height="50" fill="#94a3b8"/><circle cx="25" cy="19" r="9" fill="#e2e8f0"/><path d="M7 50Q8 29 25 29T43 50" fill="#e2e8f0"/></svg>',content_type='image/svg+xml')
  else:r.abort()
 ctx.route('**/*',route);page=ctx.new_page();page.set_default_timeout(8000);page.on('pageerror',lambda e:errors.append(str(e)[:150]))
 page.goto(origin+'/',wait_until='domcontentloaded');page.wait_for_timeout(600)
 page.locator('#btn-fill-admin').click();page.get_by_role('button',name='Login to System').click();page.wait_for_timeout(800)
 checks.append(['Demo admin login and dashboard',page.get_by_role('heading',name='Academic Dashboard').is_visible()])
 print('nav',page.locator('.nav-item[data-view]').evaluate_all('(xs)=>xs.map(x=>({view:x.dataset.view,label:x.textContent.trim()}))'))
 page.locator('.nav-item[data-view="students"]').click()
 page.locator('#btn-open-add-student-modal').click()
 for k,v in {'stu-name':'Demo Student 5','stu-father-name':'Demo Guardian 5','stu-dob':'2005-01-01','stu-cnic':'00000-0000000-0','stu-phone':'00000000000','stu-email':'demo5@example.test','stu-address':'Fictional address','stu-photo':'','stu-id':'DEMO-005','stu-session':'2026','stu-admission-date':'2025-01-01'}.items():page.locator('#'+k).fill(v)
 page.locator('#stu-dept').select_option('BSIT');page.locator('#stu-class').select_option('Demo Class 4A');page.locator('#stu-semester').select_option('Semester 4')
 page.locator('#btn-save-student-submit').click();page.wait_for_timeout(400)
 checks.append(['Register synthetic student (DEMO-005)', page.get_by_text('Demo Student 5',exact=True).count()>0])
 page.reload(wait_until='domcontentloaded');page.wait_for_timeout(500);page.locator('.nav-item[data-view="students"]').click()
 checks.append(['Student persisted after reload', page.get_by_text('Demo Student 5',exact=True).count()>0])
 with page.expect_download(timeout=4000) as dl:page.locator('#btn-export-students-csv').click()
 d=dl.value; checks.append(['CSV export contains synthetic student ID', 'DEMO-005' in Path(d.path()).read_text(errors='replace')])
 page.wait_for_timeout(4600)
 page.screenshot(path=str(out/'Student_Records_Demo.png'),full_page=False)
 page.locator('.nav-item[data-view="dashboard"]').click();page.wait_for_timeout(700);page.screenshot(path=str(out/'Academic_Dashboard_Demo.png'),full_page=False)
 print(checks,errors);(out/'test-results.json').write_text(json.dumps({'checks':checks,'page_errors':errors,'seed':'Synthetic review-only records; no original demo record used, no external connections'},indent=2));browser.close()
server.shutdown()
