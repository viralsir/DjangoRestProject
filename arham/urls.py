from rest_framework.routers import DefaultRouter

from arham.views import CourseViewSet

router = DefaultRouter()
router.register('courses', CourseViewSet)

urlpatterns = router.urls