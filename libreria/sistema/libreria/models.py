from django.db import models

class Libro(models.Model):
    id = models.AutoField(primary_key=True)
    titulo = models.CharField(max_length=100, verbose_name='Título')
    imagen = models.ImageField(upload_to='imagenes/', verbose_name='Imagen', null=True)
    descripcions = models.TextField(verbose_name='Descripción', null=True)
    
    def __str__(self):
        fila = "Titulo: " +self.titulo + " - Descripción: " + self.descripcions
        return fila
    
    def delete(self, using=None, keep_parents=False):
        #eliminar la imagen de libro eliminado
        if self.imagen:
            self.imagen.storage.delete(self.imagen.name)
        super().delete(using=using, keep_parents=keep_parents)
    
     
