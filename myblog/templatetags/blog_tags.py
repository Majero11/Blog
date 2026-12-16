
from django import template 
from ..models import Post

register = template.library()

@register.simple_tag
def total_posts():
  return Post.published.count()

