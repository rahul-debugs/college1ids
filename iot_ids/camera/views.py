# # from django.http import HttpResponse, StreamingHttpResponse
# # from django.shortcuts import render, redirect
# # import cv2

# # # GLOBAL COUNTER
# # request_count = 0

# # def camera_page(request):
# #     global request_count
# #     request_count += 1

# #     if request_count < 10:
# #         return HttpResponse("📷 Camera Streaming (Safe Mode Enabled)")
# #     else:
# #         return redirect('verify')


# # def verify(request):
# #     if request.method == "POST":
# #         if request.POST.get("verify") == "its_me":
# #             return redirect('real_camera')
# #         else:
# #             return HttpResponse("❌ Unauthorized Access Attempt Detected!")
# #     return render(request, "verify.html")


# # def gen_frames():
# #     camera = cv2.VideoCapture(0)
# #     while True:
# #         success, frame = camera.read()
# #         if not success:
# #             break
# #         else:
# #             ret, buffer = cv2.imencode('.jpg', frame)
# #             frame = buffer.tobytes()
# #             yield (b'--frame\r\n'
# #                    b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')


# # def real_camera(request):
# #     return StreamingHttpResponse(gen_frames(),
# #                                   content_type='multipart/x-mixed-replace; boundary=frame')

# from django.http import HttpResponse, StreamingHttpResponse
# from django.shortcuts import render, redirect
# import cv2
# import time
# from collections import defaultdict
# from .models import AttackLog
# from .ml_model import train_model  # ✅ ML import

# # -------------------------------
# # GLOBAL VARIABLES
# # -------------------------------
# request_count = 0
# request_tracker = defaultdict(list)


# # -------------------------------
# # CAMERA PAGE (ENTRY POINT)
# # -------------------------------
# def camera_page(request):
#     global request_count
#     request_count += 1

#     ip = request.META.get('REMOTE_ADDR')
#     current_time = time.time()

#     # Track requests per IP in last 10 seconds
#     request_tracker[ip].append(current_time)
#     request_tracker[ip] = [
#         t for t in request_tracker[ip]
#         if current_time - t < 10
#     ]

#     request_frequency = len(request_tracker[ip])

#     # 🚨 Detect DoS attack
#     # if request_frequency > 50 and request_frequency <= 200:
#     if request_frequency > 10:
#         AttackLog.objects.create(
#             attack_type="DoS Attack",
#             attacker_ip=ip
#         )
#         return HttpResponse("⚠ DoS Attack Detected! IP Logged")

#     # 🚨 If attack continues heavily
#     if request_frequency > 200:
#         AttackLog.objects.create(
#             attack_type="Camera Compromised",
#             attacker_ip=ip
#         )
#         return HttpResponse("🚨 Camera Compromised!")

#     # Safe mode access
#     if request_count < 10:
#         return HttpResponse("📷 Camera Streaming (Safe Mode Enabled)")
#     else:
#         return redirect('verify')


# # -------------------------------
# # VERIFY PAGE
# # -------------------------------
# def verify(request):
#     if request.method == "POST":
#         if request.POST.get("verify") == "its_me":
#             return redirect('real_camera')
#         else:
#             return HttpResponse("❌ Unauthorized Access Attempt Detected!")
#     return render(request, "verify.html")


# # -------------------------------
# # WEBCAM STREAM GENERATOR
# # -------------------------------
# def gen_frames():
#     camera = cv2.VideoCapture(0)
#     while True:
#         success, frame = camera.read()
#         if not success:
#             break
#         else:
#             ret, buffer = cv2.imencode('.jpg', frame)
#             frame = buffer.tobytes()
#             yield (b'--frame\r\n'
#                    b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')


# # -------------------------------
# # REAL CAMERA STREAM
# # -------------------------------
# def real_camera(request):
#     return StreamingHttpResponse(
#         gen_frames(),
#         content_type='multipart/x-mixed-replace; boundary=frame'
#     )


# # -------------------------------
# # DASHBOARD PAGE
# # -------------------------------
# # def dashboard(request):
# #     logs = AttackLog.objects.all().order_by('-timestamp')
# #     return render(request, "dashboard.html", {"logs": logs})

# def dashboard(request):
#     logs = AttackLog.objects.all().order_by('-timestamp')
#     total_logs = logs.count()

#     context = {
#         "logs": logs,
#         "total_logs": total_logs
#     }

#     return render(request, "dashboard.html", context)

# # -------------------------------
# # ML METRICS PAGE
# # -------------------------------
# def metrics_view(request):
#     accuracy, precision, recall, f1 = train_model()

#     context = {
#         "accuracy": round(accuracy * 100, 2),
#         "precision": round(precision * 100, 2),
#         "recall": round(recall * 100, 2),
#         "f1": round(f1 * 100, 2),
#     }

#     return render(request, "metrics.html", context)

from django.http import HttpResponse, StreamingHttpResponse
from django.shortcuts import render, redirect
import cv2
import time
from collections import defaultdict
from .models import AttackLog
from .ml_model import train_model
from django.db.models import Count, Max



# -------------------------------
# GLOBAL VARIABLES
# -------------------------------
request_tracker = defaultdict(list)


# -------------------------------
# CAMERA PAGE (ENTRY POINT)
# -------------------------------
# def camera_page(request):
#     ip = request.META.get('REMOTE_ADDR', 'Unknown')
#     current_time = time.time()

#     # Track requests per IP in last 10 seconds
#     request_tracker[ip].append(current_time)
#     request_tracker[ip] = [
#         t for t in request_tracker[ip]
#         if current_time - t < 10
#     ]

#     request_frequency = len(request_tracker[ip])

#     # 1️⃣ DoS Attack
#     if 10 < request_frequency <= 30:
#         AttackLog.objects.create(
#             attack_type="DoS Attack",
#             attacker_ip=ip
#         )
#         return HttpResponse("⚠ DoS Attack Detected")

#     # 2️⃣ Brute Force Attempt
#     if 30 < request_frequency <= 50:
#         AttackLog.objects.create(
#             attack_type="Brute Force Attempt",
#             attacker_ip=ip
#         )
#         return HttpResponse("⚠ Brute Force Attempt Detected")

#     # 3️⃣ Rapid Refresh Attack
#     if 50 < request_frequency <= 70:
#         AttackLog.objects.create(
#             attack_type="Rapid Refresh Attack",
#             attacker_ip=ip
#         )
#         return HttpResponse("⚠ Rapid Refresh Attack Detected")

#     # 4️⃣ Suspicious Repeated Access
#     if 70 < request_frequency <= 100:
#         AttackLog.objects.create(
#             attack_type="Suspicious Repeated Access",
#             attacker_ip=ip
#         )
#         return HttpResponse("⚠ Suspicious Activity Detected")

#     # 5️⃣ Camera Compromised
#     if request_frequency > 100:
#         AttackLog.objects.create(
#             attack_type="Camera Compromised",
#             attacker_ip=ip
#         )
#         return HttpResponse("🚨 Camera Compromised")

#     return HttpResponse("📷 Camera Streaming (Safe)")

# def camera_page(request):
#     ip = request.META.get('REMOTE_ADDR', 'Unknown')
#     current_time = time.time()

#     request_tracker[ip].append(current_time)
#     request_tracker[ip] = [
#         t for t in request_tracker[ip]
#         if current_time - t < 10
#     ]

#     request_frequency = len(request_tracker[ip])

#     attack_type = None

#     if 10 < request_frequency <= 30:
#         attack_type = "DoS Attack"

#     elif 30 < request_frequency <= 50:
#         attack_type = "Brute Force Attempt"

#     elif 50 < request_frequency <= 70:
#         attack_type = "Rapid Refresh Attack"

#     elif 70 < request_frequency <= 100:
#         attack_type = "Suspicious Repeated Access"

#     elif request_frequency > 100:
#         attack_type = "Camera Compromised"

#     if attack_type:
#         AttackLog.objects.create(
#             attack_type=attack_type,
#             attacker_ip=ip
#         )

#         # Redirect to verify page
#         return redirect('verify')

#     return HttpResponse("📷 Camera Streaming (Safe)")

blocked_ips = set()

def camera_page(request):
    ip = request.META.get('REMOTE_ADDR', 'Unknown')

    # 🚫 Blocked IP check
    if ip in blocked_ips:
        return HttpResponse("🚫 Your IP has been blocked due to repeated attacks.")

    current_time = time.time()

    request_tracker[ip].append(current_time)
    request_tracker[ip] = [
        t for t in request_tracker[ip]
        if current_time - t < 10
    ]

    request_frequency = len(request_tracker[ip])

    attack_type = None
    severity = "LOW"

    if 10 < request_frequency <= 30:
        attack_type = "DoS Attack"
        severity = "LOW"

    elif 30 < request_frequency <= 50:
        attack_type = "Brute Force Attempt"
        severity = "MEDIUM"

    elif 50 < request_frequency <= 70:
        attack_type = "Rapid Refresh Attack"
        severity = "HIGH"

    elif 70 < request_frequency <= 100:
        attack_type = "Suspicious Repeated Access"
        severity = "HIGH"

    elif request_frequency > 100:
        attack_type = "Camera Compromised"
        severity = "CRITICAL"
        blocked_ips.add(ip)  # 🔥 Auto block

    if attack_type:
        AttackLog.objects.create(
            attack_type=attack_type,
            attacker_ip=ip,
            severity=severity,
            is_blocked=(severity == "CRITICAL")
        )
        return redirect('verify')

    return HttpResponse("📷 Camera Streaming (Safe)")


# -------------------------------
# VERIFY PAGE
# -------------------------------
# def verify(request):
#     if request.method == "POST":
#         if request.POST.get("verify") == "its_me":
#             return redirect('real_camera')
#         else:
#             return HttpResponse("❌ Unauthorized Access Attempt Detected!")

#     return render(request, "verify.html")


def verify(request):
    if request.method == "POST":
        if request.POST.get("verify") == "its_me":
            return redirect('real_camera')
        else:
            return HttpResponse("❌ Access Blocked! Unauthorized Attempt Recorded.")

    return render(request, "verify.html")


# -------------------------------
# WEBCAM STREAM GENERATOR
# -------------------------------
def gen_frames():
    camera = cv2.VideoCapture(0)

    if not camera.isOpened():
        return

    while True:
        success, frame = camera.read()
        if not success:
            break

        ret, buffer = cv2.imencode('.jpg', frame)
        frame = buffer.tobytes()

        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')

    camera.release()


# -------------------------------
# REAL CAMERA STREAM
# -------------------------------
def real_camera(request):
    return StreamingHttpResponse(
        gen_frames(),
        content_type='multipart/x-mixed-replace; boundary=frame'
    )


# -------------------------------
# DASHBOARD PAGE
# -------------------------------
# def dashboard(request):
#     logs = AttackLog.objects.all().order_by('-timestamp')
#     total_logs = logs.count()

#     context = {
#         "logs": logs,
#         "total_logs": total_logs
#     }

#     return render(request, "dashboard.html", context)

# def dashboard(request):
#     logs = AttackLog.objects.all().order_by('-timestamp')

#     total_logs = logs.count()

#     # Unique attacker IP count
#     unique_ips = logs.values('attacker_ip').distinct().count()

#     # Attack type summary
#     attack_summary = logs.values('attack_type').annotate(count=Count('attack_type'))

#     # Most frequent attack
#     most_dangerous = logs.values('attack_type') \
#                          .annotate(count=Count('attack_type')) \
#                          .order_by('-count') \
#                          .first()

#     # Latest attack timestamp
#     latest_attack = logs.aggregate(Max('timestamp'))['timestamp__max']

#     # Severity logic
#     if total_logs > 50:
#         severity = "CRITICAL"
#     elif total_logs > 20:
#         severity = "HIGH"
#     elif total_logs > 5:
#         severity = "MEDIUM"
#     elif total_logs > 0:
#         severity = "LOW"
#     else:
#         severity = "SECURE"

#     context = {
#         "logs": logs,
#         "total_logs": total_logs,
#         "unique_ips": unique_ips,
#         "attack_summary": attack_summary,
#         "most_dangerous": most_dangerous,
#         "latest_attack": latest_attack,
#         "severity": severity
#     }

#     return render(request, "dashboard.html", context)
from django.db.models.functions import TruncMinute
from django.db.models import Count

def dashboard(request):
    logs = AttackLog.objects.all().order_by('-timestamp')
    total_logs = logs.count()

    # Attack trend per minute
    trend_data = (
        AttackLog.objects
        .annotate(minute=TruncMinute('timestamp'))
        .values('minute')
        .annotate(count=Count('id'))
        .order_by('minute')
    )

    context = {
        "logs": logs,
        "total_logs": total_logs,
        "trend_data": list(trend_data),
    }

    return render(request, "dashboard.html", context)

# -------------------------------
# CLEAR LOGS FUNCTION  ✅ ADDED HERE
# -------------------------------
def clear_logs(request):
    AttackLog.objects.all().delete()
    return redirect('dashboard')


# -------------------------------
# ML METRICS PAGE
# -------------------------------
def metrics_view(request):
    accuracy, precision, recall, f1 = train_model()

    context = {
        "accuracy": round(accuracy * 100, 2),
        "precision": round(precision * 100, 2),
        "recall": round(recall * 100, 2),
        "f1": round(f1 * 100, 2),
    }

    return render(request, "metrics.html", context)
