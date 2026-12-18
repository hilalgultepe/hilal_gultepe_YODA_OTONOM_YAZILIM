import ayarlar

son_sapma = 0.0
son_aci = 0.0     # cizgi gorunurken verilen son direksiyon (kayipta yon icin)


def direksiyon_acisi(sapma, onceki_aci, gecit=False, kayip_kare=0, egim=0.0):
    global son_sapma, son_aci

    if gecit:
        return onceki_aci * ayarlar.DIREKSIYON_KAYIP_SONUMU
    if sapma is None:
        if kayip_kare <= ayarlar.TUT_KARE:
            return onceki_aci   # kisa kayip: son komutu koru
        if (kayip_kare <= ayarlar.KURTAR_KARE
                and son_sapma != 0
                and abs(son_sapma) >= ayarlar.KAYIP_ESIK):
            yon = -1 if son_sapma < 0 else 1
            if onceki_aci * yon < 0:
                return onceki_aci   # tutulan direksiyonla ters: yon degistirme
            return yon * ayarlar.KAYIP_ACISI
        return onceki_aci * ayarlar.DIREKSIYON_KAYIP_SONUMU

    if sapma != 0:
        son_sapma = (ayarlar.SAPMA_ESKI_AGIRLIK * son_sapma
                     + (1 - ayarlar.SAPMA_ESKI_AGIRLIK) * sapma)

    aci = ayarlar.KP * sapma - ayarlar.KEGIM * egim
    aci = max(-ayarlar.MAX_DIREKSIYON, min(ayarlar.MAX_DIREKSIYON, aci))
    adim = ayarlar.MAX_DIREKSIYON_ADIMI
    aci = max(onceki_aci - adim, min(onceki_aci + adim, aci))
    son_aci = aci
    return aci