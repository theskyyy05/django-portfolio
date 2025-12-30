from django.shortcuts import render

# Create your views here.

menu = [
    {'name': 'Home', 'url': '/'},
    {'name': 'About', 'url': '/about/'},
    {'name': 'Contact', 'url': '/contact/'},
    {'name': 'Gallery', 'url': '/gallery/'},
    {'name': 'Blog', 'url': '/blog/'},
]

common_context = {
    'menu': menu,
    'footer_text': '© 2025 Aakash Kumar Tiwari'
}

def home(request):
    context = {
        'title': 'Home',
        'active_page': 'home',
        'hero': {
            'name': 'Aakash Kumar Tiwari',
            'role': 'Python & Django Developer',
            'tagline': 'Building scalable backend solutions with clean code',
            'cta_text': 'View My Work',
            'cta_link': '/gallery/'
        },
        'skills': [
            'Python', 'Django', 'REST APIs', 'MySQL', 'Git', 'Machine Learning'
        ],
        'stats': [
            {'label': 'Projects', 'value': 8},
            {'label': 'Certifications', 'value': 5},
            {'label': 'Internships', 'value': 2},
        ],
    }
    context.update(common_context)
    return render(request, 'main/home.html', context)



def about(request):
    context = {
        'title': 'About',
        'active_page': 'about',
        'content': 'I am a final year ECE student passionate about development.',
    }
    context.update(common_context)
    return render(request, 'main/about.html', context)


def contact(request):
    context = {
        'title': 'Contact',
        'email': 'aakash@email.com',
        'phone': '9999999999',
    }
    context.update(common_context)
    return render(request, 'main/contact.html', context)


def gallery(request):
    context = {
        'title': 'Gallery',
        'images': ['img1.jpg', 'img2.jpg', 'img3.jpg'],
    }
    context.update(common_context)
    return render(request, 'main/gallery.html', context)


def blog(request):
    context = {
        'title': 'Blog',
        'posts': [
            {'title': 'My Django Journey', 'desc': 'Started Django development'},
            {'title': 'Why Backend?', 'desc': 'Logic and scalability'},
        ],
    }
    context.update(common_context)
    return render(request, 'main/blog.html', context)
