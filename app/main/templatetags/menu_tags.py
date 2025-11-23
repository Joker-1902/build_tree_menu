from django import template
from main.models import MenuItem
from django.urls import NoReverseMatch, reverse

register = template.Library()

def build_menu_tree(menu_items, current_url):
    menu_tree = {}
    for item in menu_items:
        parent_id = item.parent_id
        if parent_id not in menu_tree:
            menu_tree[parent_id] = []
        menu_tree[parent_id].append(item)

    def build_branch(parent_id):
        branches = []
        
        for item in menu_tree.get(parent_id, []):
            try:
                item_resolved_url = reverse(item.named_url) if item.named_url else item.url
            except NoReverseMatch:
                item_resolved_url = item.url
            
            is_active = item_resolved_url.rstrip('/') == current_url.rstrip('/')
            children = build_branch(item.id)

            is_opened = is_active or any(child["is_opened"] for child in children)

            branches.append({
                'item': item,
                'children': children,
                'is_active': is_active,
                'is_opened': is_opened
            })    
        
        
        
        return branches
    return build_branch(None)


@register.inclusion_tag('main/menu.html', takes_context=True)
def draw_menu(context, menu_name):
    request = context['request']
    current_url = request.path
    print(current_url)
    menu_items = MenuItem.objects.filter(menu_name=menu_name).select_related('parent')
    menu_tree = build_menu_tree(menu_items, current_url)

    return {
        'menu_tree': menu_tree,
        'current_url': current_url
    }