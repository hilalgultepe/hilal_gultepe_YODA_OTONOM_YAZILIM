import ayarlar

son_sapma = 0.0


def direksiyon_acisi(sapma, onceki_aci, gecit=False, kayip_kare=0, egim=0.0):
    global son_sapma

    if gecit:
        return onceki_aci * 0.9

    if sapma is None:
        if kayip_kare <= ayarlar.TUT_KARE:
            return onceki_aci   # kisa kayip: son komutu koru
        if (kayip_kare <= ayarlar.KURTAR_KARE
                and son_sapma != 0
                and abs(son_sapma) >= ayarlar.KAYIP_ESIK):
            yon = -1 if son_sapma < 0 else 1
            return yon * ayarlar.KAYIP_ACISI
        return onceki_aci * 0.9
    
    if sapma != 0:
        son_sapma = 0.7 * son_sapma + 0.3 * sapma

    aci = ayarlar.KP * sapma - ayarlar.KEGIM * egim
    aci = max(-ayarlar.MAX_DIREKSIYON, min(ayarlar.MAX_DIREKSIYON, aci))
    adim = ayarlar.MAX_DIREKSIYON_ADIMI
    return max(onceki_aci - adim, min(onceki_aci + adim, aci))