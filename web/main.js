async function tambahKontak() {
    let nama = document.getElementById("nama").value;
    let telepon = document.getElementById("telepon").value;

    if (!nama || !telepon) return alert("Lengkapi data!");

    let res = await eel.tambah_kontak(nama, telepon)();

    alert(res.msg);
    muatKontak();
}

async function muatKontak() {
    let result = await eel.ambil_kontak()();

    let div = document.getElementById("kontak-list");
    div.innerHTML = "";

    result.data.forEach(k => {
        div.innerHTML += `
            <div class="kontak-item">
                <b>${k.nama}</b> (${k.telepon})
                <span class="delete-btn" onclick="hapus(${k.id})">Hapus</span><br>
                <small>${k.dibuat}</small>
            </div>
        `;
    });
}

async function hapus(id) {
    if (!confirm("Hapus kontak ini?")) return;

    let res = await eel.hapus_kontak(id)();
    alert(res.msg);
    muatKontak();
}

window.onload = muatKontak;
