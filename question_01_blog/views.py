from django.http import HttpResponse


def post_list(request):
    print("All blog posts")
    return HttpResponse("All blog posts")


def posts_by_year(request, year):
    print(f"Year: {year}")
    return HttpResponse(f"Blog posts from {year}")


def posts_by_month(request, year, month):
    print(f"Year: {year}, month: {month}")
    return HttpResponse(f"Blog posts from {year}-{month:02d}")


def post_detail(request, slug):
    print(f"Slug: {slug}")
    return HttpResponse(f"Blog post: {slug}")
