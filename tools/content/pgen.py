"""Project doc generator: project(lang, name, fence, organise, rows, parse, sort, exercises, extra=None)
organise: list of (en,id) items; rows: 20 (code_en, code_id) cells in lesson order;
parse/sort: dict(en_intro,id_intro, code_en, code_id, en_after, id_after) ; exercises: list of (en,id)."""
import os, re, json, textwrap
ROOT = 'content'
SLUGS = ['intro','variables','operators','strings','input-output','conditionals','loops','functions','collections','maps-sets','oop','interfaces','errors','modules','files','functional','memory','concurrency','testing','idioms']

def titles(lang):
    out = {}
    for f in os.listdir(f'{ROOT}/{lang}'):
        m = re.match(r'\d+-(.+)\.(en|id)\.md$', f)
        if m:
            t = re.search(r'^title: (.+)$', open(f'{ROOT}/{lang}/{f}').read(), re.M).group(1)
            out[(m.group(1), m.group(2))] = t
    return out

def old_outputs(path):
    if not os.path.exists(path): return {}
    src = open(path).read()
    return {m.group(1): m.group(2) for m in re.finditer(r'```\w+ run\n([\s\S]*?)\n```\n```output\n([\s\S]*?)```', src)}

def d(s): return textwrap.dedent(s).strip('\n')

def project(lang, name, fence, organise, rows, looks, exercises, notes=None):
    T = titles(lang)
    for loc in ('en', 'id'):
        i = 0 if loc == 'en' else 1
        path = f'{ROOT}/{lang}/project.{loc}.md'
        old = old_outputs(path)
        L = []
        if loc == 'en':
            L += ['---', f'title: Task Notes in {name}', 'level: intermediate', 'minutes: 20',
                  'summary: A complete to-do list program that uses most of what the twenty lessons teach, with a map from each part of the code back to its lesson.', '---', '',
                  '## What the program does', '',
                  'Task Notes is a to-do list you drive with typed commands. It reads one command per line, prints the result, and keeps the tasks in memory. The same program exists in every language on this site, with the same commands, so you can compare how each language solves the same problems.', '',
                  '| Command | What it does |', '| --- | --- |',
                  '| `add Buy rice #home !high` | adds a task; words starting with `#` are tags, `!high` or `!low` sets the priority |',
                  '| `list` or `list #home` | shows tasks, unfinished first, then by priority |',
                  '| `done 1`, `undo 1` | marks a task finished or unfinished |',
                  '| `remove 1` | deletes a task |', '| `find rice` | searches titles and tags |',
                  '| `stats` | counts tasks by status and by tag |', '| `export` | prints each task as one line of JSON |',
                  '| `help` | lists the commands |', '',
                  'Lines starting with `//` are ignored, so you can leave notes in the input. Mistakes such as `done 9` or an unknown command print an `error:` line and the program carries on.', '',
                  '## How it is organised', '', 'The program is split so that each part has one job:', '']
        else:
            L += ['---', f'title: Catatan Tugas dalam {name}', 'level: intermediate', 'minutes: 20',
                  'summary: Program daftar tugas lengkap yang memakai sebagian besar isi dua puluh pelajaran, dengan peta dari setiap bagian kode kembali ke pelajarannya.', '---', '',
                  '## Apa yang dilakukan program ini', '',
                  'Catatan Tugas adalah daftar tugas yang kamu kendalikan dengan perintah yang diketik. Program membaca satu perintah per baris, mencetak hasilnya, dan menyimpan tugas di memori. Program yang sama ada di setiap bahasa di situs ini, dengan perintah yang sama, sehingga kamu bisa membandingkan cara tiap bahasa memecahkan masalah yang sama.', '',
                  'Perintahnya berbahasa Inggris, seperti kebanyakan program sungguhan:', '',
                  '| Perintah | Fungsinya |', '| --- | --- |',
                  '| `add Beli beras #rumah !high` | menambah tugas; kata yang diawali `#` adalah tag, `!high` atau `!low` mengatur prioritas |',
                  '| `list` atau `list #rumah` | menampilkan tugas, yang belum selesai lebih dulu, lalu menurut prioritas |',
                  '| `done 1`, `undo 1` | menandai tugas selesai atau belum selesai |',
                  '| `remove 1` | menghapus tugas |', '| `find beras` | mencari di judul dan tag |',
                  '| `stats` | menghitung tugas menurut status dan tag |', '| `export` | mencetak setiap tugas sebagai satu baris JSON |',
                  '| `help` | menampilkan daftar perintah |', '',
                  'Baris yang diawali `//` diabaikan, jadi kamu bisa menaruh catatan di input. Kesalahan seperti `done 9` atau perintah yang tidak dikenal mencetak baris `error:` dan program tetap berjalan.', '',
                  '## Cara program disusun', '', 'Program dipecah sehingga setiap bagian punya satu tugas:', '']
        for n, item in enumerate(organise, 1):
            L.append(f'{n}. {d(item[i])}')
        L.append('')
        L.append(d(notes[i]) if notes else (
            'Keeping printing out of the task list means you could put a web page or a different interface on top of it without changing it, and you could test it directly (see the exercises below).' if loc == 'en' else
            'Karena daftar tugas tidak mencetak apa pun, kamu bisa memasang halaman web atau antarmuka lain di atasnya tanpa mengubahnya, dan kamu bisa mengujinya secara langsung (lihat latihan di bawah).'))
        L += ['', '## Where each lesson appears' if loc == 'en' else '## Tempat setiap pelajaran muncul', '',
              '| In the code | Lesson |' if loc == 'en' else '| Di dalam kode | Pelajaran |', '| --- | --- |']
        assert len(rows) == 20
        for slug, row in zip(SLUGS, rows):
            L.append(f'| {row[i]} | [{T[(slug, loc)]}](#/{lang}/{slug}) |')
        for look in looks:
            L += ['', '## ' + look['title'][i], '', d(look['intro'][i]), '']
            code = d(look['code'][i])
            L += [f'```{fence} run', code, '```', '```output', old.get(code, 'PENDING\n').rstrip('\n'), '```']
            if look.get('after'): L += ['', d(look['after'][i])]
        L += ['', '## Exercises' if loc == 'en' else '## Latihan', '']
        for n, ex in enumerate(exercises, 1):
            L.append(f'{n}. {d(ex[i])}')
        L += ['', 'The complete program is below. Its input is already filled in; change the commands and run it again.' if loc == 'en'
              else 'Program lengkapnya ada di bawah. Inputnya sudah terisi; ubah perintahnya lalu jalankan lagi.', '']
        txt = '\n'.join(L)
        assert '—' not in txt, path
        open(path, 'w').write(txt)
    import projfn  # adds "How each part works" to the docs just written
    projfn.insert(lang)
    print('wrote', lang, 'project docs')
