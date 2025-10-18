from django.urls import path
from .views import fig1_view, fig2_view, fig3_view, fig4_view, fig5_view, fig6_view, fig7_view, fig8_view, fig9_view, fig10_view, fig11_view, fig12_view, fig13_view, fig_area_trans_view, fig_area_monto_view, fig_silhouette_view, fig17_view, fig18_view, fig19_view

views = [
    ('fig1', fig1_view.Fig1View),
    ('fig2', fig2_view.Fig2View),
    ('fig3', fig3_view.Fig3View),
    ('fig4', fig4_view.Fig4View),
    ('fig5', fig5_view.Fig5View),
    ('fig6', fig6_view.Fig6View),
    ('fig7', fig7_view.Fig7View),
    ('fig8', fig8_view.Fig8View),
    ('fig9', fig9_view.Fig9View),
    ('fig10', fig10_view.Fig10View),
    ('fig11', fig11_view.Fig11View),
    ('fig12', fig12_view.Fig12View),
    ('fig13', fig13_view.Fig13View),
    ('fig-area-trans', fig_area_trans_view.FigAreaTransView),
    ('fig-area-monto', fig_area_monto_view.FigAreaMontoView),
    ('fig-silhouette', fig_silhouette_view.FigSilhouetteView),
    ('fig17', fig17_view.Fig17View),
    ('fig18', fig18_view.Fig18View),
    ('fig19', fig19_view.Fig19View),
]

urlpatterns = [
    path(f'{name}/', view.as_view(), name=f'{name}-json')
    for name, view in views
]
