from .forms import LibroForm
from django.shortcuts import render, redirect, get_object_or_404
from .models import Libro
from django.http import HttpResponse
try:
    from reportlab.pdfgen import canvas
    from reportlab.lib.pagesizes import letter
    REPORTLAB_AVAILABLE = True
except ImportError:
    REPORTLAB_AVAILABLE = False
from io import BytesIO

def lista_libros(request):
    libros = Libro.objects.all()
    return render(request, 'biblioteca/lista.html', {'libros': libros})

def agregar_libro(request):
    if request.method == 'POST':
        form = LibroForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_libros')
    else:
        form = LibroForm()
    return render(request, 'biblioteca/agregar.html', {'form': form})

def editar_libro(request, pk):
    libro = get_object_or_404(Libro, pk=pk)
    if request.method == 'POST':
        form = LibroForm(request.POST, instance=libro)
        if form.is_valid():
            form.save()
            return redirect('lista_libros')
    else:
        form = LibroForm(instance=libro)
    return render(request, 'biblioteca/editar.html', {'form': form, 'libro': libro})

def eliminar_libro(request, pk):
    libro = get_object_or_404(Libro, pk=pk)
    libro.delete()
    return redirect('lista_libros')

def generar_pdf(request):
    if not REPORTLAB_AVAILABLE:
        return HttpResponse("ReportLab no está instalado.", status=500)
    # Crear respuesta como archivo PDF
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="lista_libros.pdf"'
    # Crear lienzo PDF
    p = canvas.Canvas(response, pagesize=letter)
    p.setFont("Helvetica", 12)
    # Título
    p.drawString(100, 750, "Lista de Libros")
    libros = Libro.objects.all()
    y = 720  # posición inicial
    for libro in libros:
        texto = f"{libro.titulo} - {libro.autor} - {libro.editorial} - {libro.anio_publicacion}"
        p.drawString(80, y, texto)
        y -= 20  # Espaciado entre líneas
        # Crear nueva página si se llena
        if y < 50:
            p.showPage()
            p.setFont("Helvetica", 12)
            y = 750
    p.showPage()
    p.save()
    return response       