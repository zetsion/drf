from .models import Employee
import django_filters


class FiltersEmployee(django_filters.FilterSet):
    desination= django_filters.CharFilter(field_name='desination',lookup_expr='iexact')
    name= django_filters.CharFilter(field_name='name',lookup_expr='icontains')
    id_min=django_filters.CharFilter(method='filter_by_id_range',label='From Employee ID')
    id_max=django_filters.CharFilter(method='filter_by_id_range',label='To Employee ID')

    class Meta:
        model= Employee
        fields=['desination','name','id_min','id_max']
    def filter_by_id_range(self, queryset, name, value):
        if name=='id_min':
            return queryset.filter(employee_id__gte=value)
        elif name=='id_max':
            return queryset.filter(employee_id__lte=value)
        return queryset