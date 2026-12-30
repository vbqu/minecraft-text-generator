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
    page.goto(Path(__file__).with_name('index.html').resolve().as_uri())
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
    browser.close()
    print('TabGlyph passed')
