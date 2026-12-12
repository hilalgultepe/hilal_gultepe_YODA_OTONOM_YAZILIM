"""Engelden kacinma durum makinesi: SERIT -> KAC -> DON -> SERIT."""
import ayarlar


class Kacinma:
    def __init__(self):
        self.durum = "SERIT"
        self.hedef_x = float(ayarlar.HEDEF_X)
        self.kalan = 0.0

    def guncelle(self, mesafe, yol_adimi):
        """mesafe: onteki engel (m), yol_adimi: bu adimda alinan yol (m).
        Dondurur: (hedef_x, dur_mu)"""
        if self.durum == "SERIT":
            if mesafe < ayarlar.KACIS_BASLAT_MESAFESI:
                self.durum = "KAC"
                self.kalan = (mesafe + ayarlar.ENGEL_UZUNLUGU
                              + ayarlar.GUVENLI_PAYI)
        elif self.durum == "KAC":
            self.kalan -= yol_adimi
            if self.kalan <= 0:
                self.durum = "DON"
        elif self.durum == "DON":
            if abs(self.hedef_x - ayarlar.HEDEF_X) < 1.0:
                self.durum = "SERIT"

        istenen = ayarlar.HEDEF_X_SOL if self.durum == "KAC" else ayarlar.HEDEF_X
        adim = ayarlar.KAYMA_ADIMI if self.durum == "KAC" else ayarlar.DONUS_ADIMI
        fark = istenen - self.hedef_x
        fark = max(-adim, min(adim, fark))
        self.hedef_x += fark

        dur = mesafe < ayarlar.ENGEL_DUR_MESAFESI
        return int(self.hedef_x), dur