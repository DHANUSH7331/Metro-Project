from django.shortcuts import render,HttpResponse
from django.conf import settings
from django.core.mail import EmailMessage
from .utils import generate_qr_code
from django.contrib.auth.decorators import login_required
import cv2

# Create your views here.
@login_required(login_url='login')
def index(request):
    return render(request,'index.html')


def book_ticket(request):
    qr_image = None
    if request.method == 'POST':
        From = request.POST.get('from')
        To = request.POST.get('to')
        Mail = request.POST.get('email')
        request.session['From'] = From
        print(From,To)
        ticket_info = f"From: {From}, To: {To}"
        qr_image = generate_qr_code(ticket_info)
        print(qr_image)
        email = EmailMessage("Thank you for booking", ticket_info, settings.EMAIL_HOST_USER, [Mail])
        email.attach("ticket_qr.png", qr_image.getvalue(), "image/png")
        email.send()
        return render(request, 'ticket_booked.html')
    return render(request, 'Booking.html', {'qr_image': qr_image})

def Qr_code_scanner(request):
    if request.method == 'POST':
        user_Station = request.session.get('From')
        print(user_Station)
        cap = cv2.VideoCapture(0)    # Open the default camera (0)
        detector = cv2.QRCodeDetector()     # Initialize the QR code detector
        while True:
            _, qr_img = cap.read()
            data, bbox, _ = detector.detectAndDecode(qr_img)
            if data:
                cap.release()
                cv2.destroyAllWindows()
                qr_from_station = data.split(",")[0].split(":")[1].strip()
                if qr_from_station == user_Station:
                    return render(request,'valid.html')
                else:
                    return HttpResponse("Invalid ticket. Please check your QR code.")
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
        cap.release()
    return render(request,'qr_scanner.html')