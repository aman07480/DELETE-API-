# Delete a API
class StudentDeleteAPI(GenericAPIView):
    serializer_class = StudentManagementSerializer
    queryset = StudentManagement.objects.all()

    def delete(self, request, pk):
        try:
            student = self.get_queryset().get(pk=pk)
            student.delete()
            return Response({'message': 'Student deleted successfully!'}, status=status.HTTP_200_OK)
        except StudentManagement.DoesNotExist:
            return Response({'error': 'Student not found'}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)