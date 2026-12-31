"""Offline browser tests by vbqu."""
import io
import json
import os
import zipfile
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright


def download(selector):
    with page.expect_download() as job:
        page.click(selector)
    return job.value.path().read_bytes()


with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.getenv('CHROMIUM'))
    page = browser.new_page(offline=True, viewport={'width': 1230, 'height': 950})
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.set_default_timeout(4000)
    page.goto(Path(__file__).with_name('classic.html').resolve().as_uri())
    assert not errors, errors
    if os.getenv('SCREENSHOT'):
        page.screenshot(path='preview.png', full_page=True)
    page.set_viewport_size({'width': 360, 'height': 800})
    assert page.evaluate('document.body.scrollWidth <= innerWidth')
    data = download('#png')
    image = Image.open(io.BytesIO(data))
    assert image.mode == 'RGBA' and image.getchannel('A').getextrema() == (0, 255)
    if os.getenv('SCREENSHOT'):
        Path('DiamondFFA.png').write_bytes(data)
    with zipfile.ZipFile(io.BytesIO(download('#zip'))) as z:
        assert z.testzip() is None
        provider = json.loads(z.read('assets/minecraft/font/default.json'))['providers'][0]
        glyph = Image.open(io.BytesIO(z.read('assets/tabglyph/textures/font/title.png')))
        assert glyph.height == provider['height']
        assert glyph.width * 10 == image.width
        assert provider['chars'] == [z.read('glyph.txt').decode()] == ['\ue001']
    page.fill('#title', 'Český Příběh')
    assert page.is_enabled('#png')
    page.check('#caps')
    page.uncheck('#outline')
    page.select_option('#theme', label='Amethyst')
    assert download('#png') != data
    page.fill('#title', '👍')
    assert page.is_disabled('#png')
    page.click('#reset')
    assert download('#png') == data
    assert not errors, errors
    page.set_default_timeout(25000)
    page.goto(Path(__file__).with_name('index.html').resolve().as_uri())
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.set_viewport_size({'width': 1360, 'height': 940})
    if os.getenv('SCREENSHOT'):
        page.screenshot(path='studio.png', full_page=True)
    page.fill('#words', 'COMO\nHACER\nESTOS\nTIPOS\nDE TEXTO')
    data = download('#download')
    img = Image.open(io.BytesIO(data))
    assert img.mode == 'RGBA' and img.getchannel('A').getextrema() == (0, 255)
    if os.getenv('SCREENSHOT'):
        Path('materials.png').write_bytes(data)
    gold = download('#exp')
    lines = page.locator('#lines button')
    lines.nth(1).click()
    style = download('#exp')
    assert json.loads(style)['pattern'] == 'Stars'
    page.click('#shuffle')
    assert download('#exp') != style
    def load_style(raw, message):
        page.set_input_files('#file', {'name': 'style.json',
                            'mimeType': 'application/json', 'buffer': raw})
        page.locator('#notice').filter(has_text=message).wait_for()
    load_style(style, 'Imported')
    assert download('#download') == data
    load_style(b'{}', 'Invalid')
    assert json.loads(download('#exp')) == json.loads(style)
    page.fill('#Top', '#00ff88')
    page.select_option('#pattern', 'Pixels')
    custom = download('#exp')
    assert json.loads(custom)['Top'] == '#00ff88'
    page.fill('#name', 'Ocean')
    page.click('#save')
    lines.first.click()
    assert download('#exp') == gold
    page.reload()
    page.select_option('#saved', label='Ocean')
    assert json.loads(download('#exp')) == json.loads(custom)
    lines.nth(1).click()
    page.select_option('#saved', label='Ocean')
    assert json.loads(download('#exp')) == json.loads(custom)
    for invalid in ['', 'A'*25, 'A\n'*5+'B', '👍']:
        page.fill('#words', invalid)
        assert page.is_disabled('#download')
    assert not errors, errors
    browser.close()
    print('TabGlyph passed')
