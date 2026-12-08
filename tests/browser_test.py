from pathlib import Path
from playwright.sync_api import sync_playwright
import subprocess, time, socket
ROOT=Path(__file__).resolve().parents[1]
with socket.socket() as sock:
 sock.bind(('127.0.0.1',0)); PORT=sock.getsockname()[1]
server=subprocess.Popen(['python','-m','http.server',str(PORT),'--bind','127.0.0.1'],cwd=ROOT,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
url=f'http://127.0.0.1:{PORT}/'
try:
 time.sleep(.25)
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage']); ctx=b.new_context(timezone_id='Australia/Sydney'); errors=[]
  def page(path):
   p=ctx.new_page();p.on('pageerror',lambda e:errors.append(str(e)));p.on('dialog',lambda d:d.accept('Approved' if d.type=='prompt' else None));p.goto(url+path);p.evaluate('LUWDB.ready');p.wait_for_function('window.LUWDB && LUWDB.read()?.schema===4');return p
  def login(p,email,owner=False):
   if not owner:p.locator('#auth-login').click()
   p.locator('#auth-email').fill(email);p.get_by_role('button',name='Continue',exact=True).click();p.locator('#auth-code').fill('123456');p.get_by_role('button',name='Verify and log in').click();assert 'Incorrect code' in p.locator('.auth-error').inner_text();p.locator('#auth-code').fill('000000');p.get_by_role('button',name='Verify and log in').click();p.wait_for_function('!!LUWAuth.email()');p.wait_for_timeout(150)
  def snap(p):return p.evaluate('LUWDB.read()')
  def wait(p,expr):p.wait_for_function(expr,timeout=5000)
  def check(name):print('PASS',name,flush=True)
  o=page('owner.html');o.get_by_role('heading',name='Pets today').wait_for();assert o.locator('#luw-auth').count()==0;assert o.locator('.petcard img').count()>=4;check('direct staff access and pet portraits')
  c=page('index.html');login(c,'emma.patel@example.com');c.get_by_role('button',name='My account',exact=True).first.click();assert 'Archie' in c.locator('#app').inner_text();assert 'Milo' not in c.locator('#app').inner_text();check('customer record separation')
  date=c.evaluate("(()=>{let d=LUWDB.plus(LUWDB.today(),3);while(LUWDB.closed(LUWDB.read(),d))d=LUWDB.plus(d,1);return d})()")
  c.get_by_role('button',name='Book daycare',exact=True).click();c.locator(f'[data-date="{date}"]').click();c.locator('[data-session="full"]').click();c.get_by_role('button',name='Review booking').click();c.get_by_role('button',name='Continue to checkout').click();c.locator('[data-payment="credits"]').click();c.get_by_role('button',name='Confirm with credits').click();wait(o,f"LUWDB.read().bookings.some(b=>b.dog===3&&b.date==='{date}')");r=snap(o);new=next(b for b in r['bookings'] if b['dog']==3 and b['date']==date);bid=new['id'];assert r['dogs'][2]['credits']==3;check('cross-tab booking and atomic credit deduction')
  c.get_by_role('button',name='My account',exact=True).last.click();c.locator(f'[data-cancel="{bid}"]').click();wait(o,f"LUWDB.read().bookings.find(b=>b.id==={bid}).status==='Cancellation requested'");o.evaluate(f'declineCancellation({bid})');wait(c,f"LUWDB.read().bookings.find(b=>b.id==={bid}).status==='Requested'");assert c.locator(f'[data-cancel="{bid}"]').is_visible();o.evaluate(f"transition({bid},'Declined')");wait(c,"LUWDB.read().dogs.find(d=>d.id===3).credits===4");check('declined cancellation restores customer action; declined booking restores credit')
  c.get_by_role('button',name='Top up a package').click();c.get_by_role('button',name='Request package').click();wait(o,'LUWDB.read().orders.length===1');assert snap(o)['dogs'][2]['credits']==4;o.evaluate('recordOrder(1)');wait(c,'LUWDB.read().orders[0].status==="Paid"');assert snap(c)['dogs'][2]['credits']==9;check('package credit only after payment')
  c.get_by_role('button',name='Back to home').click();c.get_by_role('button',name='Daycare packages').click();c.get_by_role('button',name='Memberships',exact=True).click();c.locator('#enquiryNote').fill('Two visits per week');c.get_by_role('button',name='Request membership information').click();wait(o,'LUWDB.read().requests.some(r=>r.type==="Membership")');check('membership enquiry reaches owner')
  c.get_by_role('button',name='Back to home').click();c.get_by_role('button',name='New here?').click();c.locator('#owner').fill('Emma Patel');c.locator('#dog').fill('Poppy');c.locator('#regPhone').fill('0400000123');assessment=c.evaluate("(()=>{let d=LUWDB.plus(LUWDB.today(),1);while(LUWDB.closed(LUWDB.read(),d)||new Date(d+'T12:00:00').getDay()===1)d=LUWDB.plus(d,1);return d})()");c.locator('#regDate').fill(assessment);c.get_by_role('button',name='Submit request').click();wait(o,'LUWDB.read().dogs.some(d=>d.dog==="Poppy")');newdog=next(d for d in snap(o)['dogs'] if d['dog']=='Poppy');assert newdog['assessment']=='Pending';aid=next(x['id'] for x in snap(o)['bookings'] if x['dog']==newdog['id']);assert snap(o)['bookings'][-1]['session']=='Assessment';check('registration and assessment request')
  c.get_by_role('button',name='My account',exact=True).last.click();c.locator('#petSelect').select_option(str(newdog['id']));c.locator('#vaxFile').set_input_files({'name':'certificate.pdf','mimeType':'application/pdf','buffer':b'%PDF-1.4 sample'});c.get_by_role('button',name='Submit certificate').click();wait(o,'LUWDB.read().documents.length===1');assert snap(o)['documents'][0]['dogId']==newdog['id'];check('certificate upload linked by ID')
  # shared rules tested through actual IndexedDB transactions in browser
  c.evaluate("""async()=>{const db=LUWDB.read(),p=db.dogs.find(d=>d.dog==='Poppy');for(const [date,dog] of [['2026-12-25',db.dogs[0]],['2027-01-01',db.dogs[0]],[LUWDB.plus(LUWDB.today(),3),p]]){let blocked=false;try{LUWDB.validate(db,dog,date,'Full day')}catch(e){blocked=true}if(!blocked)throw Error('rule failed')}const rev=db.rev;try{await LUWDB.mutate(x=>{x.dogs[0].credits=99;throw Error('rollback')})}catch(e){}if(LUWDB.read().dogs[0].credits===99)throw Error('rollback failed');await LUWDB.refresh();if(LUWDB.read().rev!==rev)throw Error('revision changed on aborted transaction');}""");check('holiday and assessment blocking; atomic rollback')
  o.reload();o.get_by_role('heading',name='Pets today').wait_for();assert any(d['dog']=='Poppy' for d in snap(o)['dogs']);o.evaluate('resetDemo()');wait(c,'!LUWDB.read().dogs.some(d=>d.dog==="Poppy")');assert not snap(c)['orders'] and not snap(c)['documents'];check('persistence across reload and clean shared reset')
  assert not errors,errors;check('no uncaught JavaScript errors');b.close()
finally:server.terminate()
