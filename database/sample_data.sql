INSERT INTO products(name,brand,category,description,price,stock_quantity) VALUES
('Noir Essence','Maison Élan','For Him','A confident blend of cedarwood, spice and warm amber.',3499,25),
('Rose Lumière','Atelier Fleur','For Her','Soft rose petals balanced with musk and delicate vanilla.',4299,18),
('Citrus Atelier','Scent Lab','Unisex','Bright bergamot and fresh citrus over a clean woody base.',2799,30),
('Oud Royale','Maison Élan','For Him','Rich oud, saffron and smoky woods for evening wear.',5999,12),
('Vanilla Muse','Atelier Fleur','For Her','Creamy vanilla, jasmine and sandalwood in a warm finish.',3899,20),
('Coastal Air','Scent Lab','Unisex','Fresh marine notes, green herbs and driftwood.',3199,22),
('Amber Dusk','Maison Élan','Unisex','Golden amber, soft spice and smooth tonka bean.',4599,15),
('Petal No. 5','Atelier Fleur','For Her','A modern floral fragrance with peony and white musk.',3699,16)
ON CONFLICT (name,brand) DO NOTHING;
