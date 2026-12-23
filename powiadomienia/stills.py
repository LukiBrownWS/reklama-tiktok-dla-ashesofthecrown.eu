"""Dodatkowe kadry (stajnia, łąka) do filmu "powiadomienia"."""
from PIL import Image, ImageFilter, ImageEnhance

for name, f, box in (('st', 'gra-stajnia-2026-10-28', (303, 60, 977, 640)), ('la', 'kadr-laka', (440, 0, 1160, 619))):
    c = Image.open(f'site/{f}.webp').convert('RGB').crop(box)
    c.resize((1000, 860), Image.LANCZOS).filter(ImageFilter.UnsharpMask(3, 60, 2)).save(f'clip/{name}_0.jpg', quality=93)
    b = c.resize((108, 192)).filter(ImageFilter.GaussianBlur(7)).resize((540, 960), Image.BICUBIC)
    ImageEnhance.Brightness(b).enhance(.38).save(f'clip/{name}_bg.jpg', quality=88)
