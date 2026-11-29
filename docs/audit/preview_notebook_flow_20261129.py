"""Local-only visual inspection of the exported notebook."""
from pathlib import Path
import json
from playwright.sync_api import sync_playwright

root=Path(__file__).resolve().parents[2]
base=root/'artifacts/notebook_editorial_20261129'
out=root/json.loads((base/'latest.json').read_text())['artifact']
with sync_playwright() as p:
    browser=p.chromium.launch(headless=True)
    page=browser.new_page(viewport={'width':1440,'height':1100},device_scale_factor=1)
    page.route('https://**/*',lambda route:route.abort())
    page.route('http://**/*',lambda route:route.abort())
    page.goto((out/'notebook_review.html').as_uri(),wait_until='load')
    for name,prefix in [('opening','DA-GAFS'),('transition','Part 10'),('dagafs','Part 11'),('summary','Part 12')]:
        locator=page.get_by_role('heading').filter(has_text=prefix).first
        locator.scroll_into_view_if_needed()
        page.screenshot(path=str(out/f'{name}.png'))
    details=page.locator('summary').filter(has_text='Historical SHAP diagnostics')
    details.scroll_into_view_if_needed()
    collapsed=details.evaluate('(e)=>!e.parentElement.open')
    assert collapsed
    audit_note=page.locator('summary').filter(has_text='Provenance and historical audit notes')
    assert audit_note.count()==1
    assert audit_note.evaluate('(e)=>!e.parentElement.open')
    assert not audit_note.locator('..').locator('p').is_visible()
    page.screenshot(path=str(out/'shap_note.png'))
    (out/'visual_checks.json').write_text(json.dumps({'local_html_loaded':True,
        'historical_shap_note_collapsed':collapsed,'historical_audit_body_hidden':True,'screenshots':['opening.png','transition.png',
        'dagafs.png','summary.png','shap_note.png'],'network_requests_blocked':True},indent=2))
    browser.close()
print('Local notebook screenshots captured; historical diagnostics collapsed by default.')
