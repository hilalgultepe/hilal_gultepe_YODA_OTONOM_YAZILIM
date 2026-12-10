"""Serit sapmasindan direksiyon acisi hesaplayan fonksiyonlar."""
import ayarlar


def direksiyon_acisi(sapma, onceki_aci):
    """P kontrolcusu: sapmayla orantili direksiyon acisi dondurur.

    Cizgi gorunmuyorsa (sapma None) onceki direksiyon acisini korur.
    """
    if sapma is None:
        return onceki_aci

    aci = ayarlar.KP * sapma
    return max(-ayarlar.MAX_DIREKSIYON, min(ayarlar.MAX_DIREKSIYON, aci))