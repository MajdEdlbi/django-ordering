from django.views import generic

from .models import MEAL_TYPE, Item


class MenuListView(generic.ListView):
    """Public menu: only available items, grouped by meal type in the template."""

    queryset = Item.objects.filter(status=True).order_by("-date_created")
    template_name = "index.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["meals"] = MEAL_TYPE
        return context


class MenuItemDetail(generic.DetailView):
    queryset = Item.objects.filter(status=True)
    template_name = "menu_item_detail.html"
