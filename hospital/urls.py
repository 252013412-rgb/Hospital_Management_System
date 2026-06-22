from rest_framework.routers import DefaultRouter

from .views import (
    DepartmentViewSet,
    DoctorViewSet,
    PatientViewSet,
    AppointmentViewSet,
    PrescriptionViewSet,
    MedicineViewSet,
    BillViewSet,
)

router = DefaultRouter()

router.register(r'departments', DepartmentViewSet)
router.register(r'doctors', DoctorViewSet)
router.register(r'patients', PatientViewSet)
router.register(r'appointments', AppointmentViewSet)
router.register(r'prescriptions', PrescriptionViewSet)
router.register(r'medicines', MedicineViewSet)
router.register(r'bills', BillViewSet)

urlpatterns = router.urls