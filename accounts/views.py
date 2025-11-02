from rest_framework.response import Response
from rest_framework import status, generics
from rest_framework.permissions import *
from .models import *
from .serializers import *
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.exceptions import PermissionDenied
from .tasks import send_rsvp_confirmation



class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            refresh = RefreshToken.for_user(user)
            return Response({
                'message': 'User registered successfully!',
                'refresh': str(refresh),
                'access': str(refresh.access_token)
            }, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



class UserProfileView(generics.RetrieveAPIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, *args, **kwargs):
        profile = UserProfile.objects.get(user=request.user)
        return Response({
            'username': request.user.username,
            'email': request.user.email,
            'full_name': profile.full_name,
            'role': profile.role
        })
    

class EventView(generics.GenericAPIView):
    serializer_class = EventSerializer
    permission_classes = [IsAuthenticated]
    queryset = Event.objects.all()

    
    def get(self, request, pk=None):
        if pk:
            # Get details of one event
            try:
                event = Event.objects.get(pk=pk)
            except Event.DoesNotExist:
                return Response({"error": "Event not found"}, status=status.HTTP_404_NOT_FOUND)
            
            serializer = EventSerializer(event)
            return Response(serializer.data)
        
        
        events = Event.objects.all()
        serializer = EventSerializer(events, many=True)
        return Response(serializer.data)

    
    def post(self, request):
        serializer = EventSerializer(data=request.data, context={'request': request})
        serializer.is_valid(raise_exception=True)

        user = request.user
        profile = getattr(user, 'userprofile', None)
        if not profile or profile.role != 'organizer':
            raise PermissionDenied("Only organizers can create events.")

        serializer.save(organizer=user)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    
    def put(self, request, pk=None):
        try:
            event = Event.objects.get(pk=pk)
        except Event.DoesNotExist:
            return Response({"error": "Event not found"}, status=status.HTTP_404_NOT_FOUND)

        user = request.user
        profile = getattr(user, 'userprofile', None)
        if not profile or profile.role != 'organizer' or event.organizer != user:
            raise PermissionDenied("You can only update your own events as an organizer.")

        serializer = EventSerializer(event, data=request.data, context={'request': request})
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)

    
    def delete(self, request, pk=None):
        try:
            event = Event.objects.get(pk=pk)
        except Event.DoesNotExist:
            return Response({"error": "Event not found"}, status=status.HTTP_404_NOT_FOUND)

        user = request.user
        profile = getattr(user, 'userprofile', None)
        if not profile or profile.role != 'organizer' or event.organizer != user:
            raise PermissionDenied("You can only delete your own events as an organizer.")

        event.delete()
        return Response({"message": "Event deleted successfully"}, status=status.HTTP_204_NO_CONTENT)

class RSVPView(generics.GenericAPIView):
    serializer_class=RSVPSerializer
    permission_classes=[IsAuthenticated]
    def post(self,request,pk=None):
        try:
            event=Event.objects.get(pk=pk)
            user=request.user

            if RSVP.objects.filter(user=user,event=event).exists():

                return Response({"detail": "You have already RSVPed for this event."},status=status.HTTP_400_BAD_REQUEST)

            serializer = RSVPSerializer(data=request.data, context={'request': request})
            serializer.is_valid(raise_exception=True)
            serializer.save(event=event,user=user)

            # send_rsvp_confirmation(user.email,event.title)

            return Response(serializer.data,status=status.HTTP_201_CREATED)
        
        except Exception as e:
            print(e)
            return Response({"Error":"Event Not found"},status=status.HTTP_404_NOT_FOUND)
        
    
    def patch(self,request,pk=None,user_id=None):
        try:
            # event=Event.objects.get(pk=pk)
            # user=self.request.user


            # rsvp=RSVP.objects.get(user=user,event=event)
            # if RSVP.objects.filter(user=user,event=event).exists():
            #     serializer=self.get_serializer(rsvp,data=request.data,partial=True)
            #     serializer.is_valid(raise_exception=True)
            #     serializer.save()

            #     return Response(serializer.data,status=status.HTTP_202_ACCEPTED)

            # return Response({"Error":"Data Not found"},status=status.HTTP_400_BAD_REQUEST)

            if(pk and user_id):
                event=Event.objects.get(pk=pk)
                user=User.objects.get(pk=user_id)

                rsvp=RSVP.objects.get(event=event,user=user)

                if rsvp:
                    serializer=self.get_serializer(rsvp,data=request.data,partial=True)
                    serializer.is_valid(raise_exception=True)

                    serializer.save()
                    return Response(serializer.data,status=status.HTTP_202_ACCEPTED)

            else:
                return Response({"Error": "Event ID Not found"}, status=status.HTTP_400_BAD_REQUEST) if pk is None else Response({"Error": "User ID Not found"}, status=status.HTTP_400_BAD_REQUEST)


        except:
            return Response({"Error":"Event Not found"},status=status.HTTP_404_NOT_FOUND)


class ReviewView(generics.GenericAPIView):

    serializer_class = ReviewSerializer
    permission_classes = [IsAuthenticated]

    def get(self,request,pk=None):

        try:
            event=Event.objects.get(pk=pk)
        except:
            return Response({"Error":"Event Not found"},status=status.HTTP_404_NOT_FOUND)
        
        reviews=Review.objects.filter(event=event)
        serializer=self.get_serializer(reviews,many=True)

        

        return Response(serializer.data,status=status.HTTP_200_OK)
    

    def patch(self,request,pk=None):

            try:
                event=Event.objects.get(pk=pk)
            except:
                return Response({"Error":"Event Not found"},status=status.HTTP_404_NOT_FOUND)
            
            review=Review.objects.get(event=event,user=request.user)
            serializer=self.get_serializer(review,data=request.data,partial=True)
            serializer.is_valid(raise_exception=True)

            serializer.save()

            return Response(serializer.data,status=status.HTTP_202_ACCEPTED)
            