# AI Coding Guidelines for Sistema Biblioteca

## Project Overview
Django 6.0 library management system with Bootstrap UI. Single-app architecture managing book catalog with CRUD operations and PDF export.

## Architecture Patterns

### Data Model
- **Libro model**: `titulo`, `autor`, `editorial`, `anio_publicacion` (CharField/IntegerField)
- SQLite database with Django migrations
- Use `Libro.objects.all()` for queries, `get_object_or_404(Libro, pk=pk)` for retrieval

### Views & URLs
- Function-based views in `biblioteca/views.py`
- URL patterns: `path('editar/<int:pk>/', views.editar_libro, name='editar_libro')`
- Standard CRUD: `lista_libros`, `agregar_libro`, `editar_libro`, `eliminar_libro`
- PDF generation view with ReportLab fallback: check `REPORTLAB_AVAILABLE` flag before generating

### Forms & Templates
- **LibroForm**: `forms.ModelForm` with `fields = '__all__'`
- Templates in `biblioteca/templates/biblioteca/` extending `base.html`
- Bootstrap 5.3.2 + custom CSS in `biblioteca/static/biblioteca/estilos.css`
- Spanish interface with confirmation dialogs (`onclick="return confirm('¿Seguro que deseas eliminar este libro?');"`)
- Manual form rendering: use `<input value="{{ form.field.value }}">` for edit forms, not `{{ form.as_p }}`

### Key Conventions
- Spanish field names and UI text
- Bootstrap icons (`bi bi-book`, `bi bi-plus`)
- Template inheritance with `{% block content %}`
- Static files loaded via `{% load static %}` and `{% static 'biblioteca/estilos.css' %}`
- URL references use named patterns: `{% url 'lista_libros' %}`
- Card-based layout with `row justify-content-center` and `col-md-6`

## Development Workflow

### Commands
```bash
python manage.py runserver        # Start dev server
python manage.py makemigrations   # Create migrations
python manage.py migrate          # Apply migrations
python manage.py createsuperuser  # Admin user
```

### Dependencies
- Core: Django 6.0, gunicorn, asgiref
- Optional: ReportLab for PDF generation (graceful import handling)
- UI: Bootstrap 5.3.2 CDN, Bootstrap Icons

### File Structure
- Settings: `sistema_biblioteca/settings.py` (DEBUG=True, ALLOWED_HOSTS=['*'])
- App logic: `biblioteca/` directory
- Templates: `biblioteca/templates/biblioteca/`
- Static: `biblioteca/static/biblioteca/`

## Common Patterns

### View Template
```python
def view_name(request, pk=None):
    if pk:
        obj = get_object_or_404(Model, pk=pk)
    if request.method == 'POST':
        form = ModelForm(request.POST, instance=obj)
        if form.is_valid():
            form.save()
            return redirect('list_view')
    else:
        form = ModelForm(instance=obj)
    return render(request, 'app/template.html', {'form': form, 'obj': obj})
```

### Template Structure
```html
{% extends 'biblioteca/base.html' %}
{% load static %}
{% block content %}
<div class="row justify-content-center">
    <div class="col-md-6">
        <div class="card shadow">
            <div class="card-body">
                <h3 class="text-primary text-start mb-4"><i class="bi bi-icon"></i> Title</h3>
                <!-- Content -->
            </div>
        </div>
    </div>
</div>
{% endblock %}
```

### Migration History
- Started with Libro model (BigAutoField)
- Briefly added Alumno model (removed in 0003)
- Field type changes: BigAutoField ↔ AutoField

## Quality Checks
- Test PDF generation: Check `REPORTLAB_AVAILABLE` flag
- Validate forms: Use `form.is_valid()` before save
- Confirm deletions: `onclick="return confirm('message')"` in templates
- Responsive design: Bootstrap grid classes (`col-md-6`, `justify-content-center`)