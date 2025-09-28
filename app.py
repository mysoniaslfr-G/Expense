from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
pengeluaran_list = []

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        tanggal = request.form['tanggal']
        keterangan = request.form['keterangan']
        # pastikan jumlah selalu int
        jumlah = int(float(request.form['jumlah']))
        edit_index = request.form.get('index')
        
        if edit_index is not None:  # Update data
            pengeluaran_list[int(edit_index)] = {
                'tanggal': tanggal,
                'keterangan': keterangan,
                'jumlah': jumlah
            }
        else:  # Tambah data baru
            pengeluaran_list.append({
                'tanggal': tanggal,
                'keterangan': keterangan,
                'jumlah': jumlah
            })
        return redirect(url_for('index'))

    total_pengeluaran = sum(item['jumlah'] for item in pengeluaran_list)
    total_pengeluaran_str = f"Rp {total_pengeluaran:,}".replace(",", ".")
    return render_template(
        'index.html',
        pengeluaran_list=pengeluaran_list,
        total_pengeluaran=total_pengeluaran_str,
        edit_item=None,
        edit_index=None
    )

@app.route('/hapus/<int:index>')
def hapus(index):
    if 0 <= index < len(pengeluaran_list):
        pengeluaran_list.pop(index)
    return redirect(url_for('index'))

@app.route('/edit/<int:index>')
def edit(index):
    if 0 <= index < len(pengeluaran_list):
        item = pengeluaran_list[index]
        total_pengeluaran = sum(i['jumlah'] for i in pengeluaran_list)
        total_pengeluaran_str = f"Rp {total_pengeluaran:,}".replace(",", ".")
        return render_template(
            'index.html',
            pengeluaran_list=pengeluaran_list,
            total_pengeluaran=total_pengeluaran_str,
            edit_item=item,
            edit_index=index
        )
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
