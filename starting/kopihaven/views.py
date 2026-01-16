from django.shortcuts import render

# Create your views here.
def index(request):
    return render(request, 'index.html')

def about(request):
    return render(request, 'about.html')

def service(request):
    return render(request, 'service.html')

def menu(request):
    return render(request, 'menu.html')

def reservation(request):
    if request.method == 'POST':
        # 1. Tangkap Data Input
        nama = request.POST.get('nama')
        email = request.POST.get('email')
        tanggal = request.POST.get('tanggal')
        jam = request.POST.get('jam')
        jumlah_orang = request.POST.get('jumlah_orang')
        payment = request.POST.get('payment') 

        harga_per_orang = 50000
        
        try:
            jumlah_angka = int(jumlah_orang)
        except:
            jumlah_angka = 0
            
        total_bayar = jumlah_angka * harga_per_orang

        
        total_rupiah = f"Rp {total_bayar:,.0f}".replace(',', '.')

   
        context = {
            'nama': nama,
            'email': email,
            'tanggal': tanggal,
            'jam': jam,
            'jumlah': jumlah_orang,
            'payment': payment,
            'total_rupiah': total_rupiah, 
        }

        return render(request, 'reservation_succes.html', context)

    return render(request, 'reservation.html')

def testimonial(request):
    return render(request, 'testimonial.html')
