from django.db import models
from django.utils import timezone
from django.utils.text import slugify


class Project(models.Model):
    STATUS_CHOICES = [
        ('active', 'Attivo'),
        ('completed', 'Completato'),
        ('on_hold', 'In Attesa'),
        ('pending', 'In programmazione'),
    ]

    title = models.CharField(max_length=200, verbose_name="Titolo")
    slug = models.SlugField(unique=True, blank=True)
    client = models.CharField(max_length=100, verbose_name="Cliente")
    description = models.TextField(verbose_name="Descrizione")
    start_date = models.DateField(verbose_name="Data Inizio")
    deadline = models.DateField(verbose_name="Scadenza")
    status = models.CharField(
        max_length=20, choices=STATUS_CHOICES, default='active', verbose_name="Stato"
    )
    
    # Financials
    total_price = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name="Prezzo Totale")
    amount_paid = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name="Importo Pagato")
    estimated_hours = models.DecimalField(max_digits=6, decimal_places=2, default=0, verbose_name="Ore Stimate")

    @property
    def remaining_balance(self):
        return self.total_price - self.amount_paid
    
    @property
    def payment_progress(self):
        if self.total_price > 0:
            return int((self.amount_paid / self.total_price) * 100)
        return 0

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    @property
    def is_overdue(self):
        return (
            self.deadline < timezone.now().date() and
            self.status != 'completed'
        )

    @property
    def total_hours(self):
        logs = self.timelog_set.all()
        return sum(log.hours for log in logs)

    @property
    def remaining_hours(self):
        if self.estimated_hours > 0:
            return self.estimated_hours - self.total_hours
        return 0

    @property
    def hours_progress(self):
        if self.estimated_hours > 0:
            return int((self.total_hours / self.estimated_hours) * 100)
        return 0

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        from django.urls import reverse
        return reverse('projects:project_detail', kwargs={'slug': self.slug})


class ProjectPhase(models.Model):
    project = models.ForeignKey(
        Project, on_delete=models.CASCADE, related_name='phases'
    )
    name = models.CharField(max_length=100)
    is_completed = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.name


class Material(models.Model):
    project = models.ForeignKey(
        Project, on_delete=models.CASCADE, related_name='materials'
    )
    name = models.CharField(max_length=100)
    file = models.FileField(upload_to='materials/', blank=True, null=True)
    url = models.URLField(blank=True, null=True)
    notes = models.TextField(blank=True, verbose_name="Note aggiuntive")
    icon_class = models.CharField(
        max_length=50, help_text="FontAwesome class (e.g., 'fa-file-pdf')"
    )

    def __str__(self):
        return self.name


class TimeLog(models.Model):
    project = models.ForeignKey(
        Project, on_delete=models.CASCADE, related_name='timelog_set'
    )
    date = models.DateField(default=timezone.now)
    hours = models.DecimalField(max_digits=5, decimal_places=2)
    description = models.TextField(blank=True, verbose_name="Attività Svolta")

    class Meta:
        verbose_name = "Voce Progetto"
        verbose_name_plural = "Ore Progetto"

    def __str__(self):
        return f"{self.project.title} - {self.hours}h on {self.date}"
