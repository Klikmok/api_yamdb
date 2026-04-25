from rest_framework import viewsets, mixins, filters

from .permissions import IsAdminOrReadOnly

class ListCreateDestroyMixin(
    viewsets.GenericViewSet,
    mixins.ListModelMixin,
    mixins.CreateModelMixin,
    mixins.DestroyModelMixin
):
    pass

class CategoryGenreBaseViewSet(ListCreateDestroyMixin):

    filter_backends = (filters.SearchFilter,)
    search_fields = ('name',)
    lookup_field = 'slug'
    permission_classes = (IsAdminOrReadOnly,)