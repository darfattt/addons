STATUS_KINERJA_SKP = [('draft', 'Draft'), ('new', 'Baru'),
                      ('propose', 'Penilaian Pejabat Penilai'), ('rejected_manager', 'Penilaian Ditolak'),
                      ('evaluated', 'Verifikasi'), ('rejected_bkd', 'Pengajuan Ditolak Verifikatur'),
                      ('confirm', 'Target Di Terima'),
                      ('pending', 'Pending'),
                      ('propose_to_close', 'Pengajuan Closing Target'), ('closed', 'Closed'),
                      ('cancelled', 'Cancel'),
                      ('propose_correction', 'Ajukan Perubahan Target'),
                      ('correction', 'Revisi Target'),
                     ]
STATUS_KINERJA_SKP_BULANAN =   [('draft', 'Draft'), ('realisasi', 'Realisasi'),
                                ('propose', 'Pejabat Penilai'), ('rejected_manager', 'Pengajuan Ditolak Pejabat Penilai'),
                                ('appeal', 'Banding'), ('evaluated', 'Verifikatur'), ('rejected_bkd', 'Pengajuan Ditolak Verifikatur'),
                                ('propose_to_close','Pengajuan Closing Target'),('closed','Closed'),
                                ('propose_to_review','Review'),
                                ('done', 'Selesai'),
                                ('cancelled', 'Cancel')
                               ]
STATUS_REALISASI_SKP_TAHUNAN =   [('draft', 'Draft'), ('realisasi', 'Realisasi'),
                                  ('propose', 'Pejabat Penilai'), ('rejected_manager', 'Pengajuan Ditolak Pejabat Penilai'),
                                  ('appeal', 'Banding'), ('evaluated', 'Verifikatur'),
                                  ('rejected_bkd', 'Pengajuan Ditolak Verifikatur'),
                                  ('propose_to_close', 'Pengajuan Closing Target'), ('closed', 'Closed'),
                                  ('propose_to_review', 'Review'),
                                  ('done', 'Selesai'),
                                  ('cancelled', 'Cancel')
                                 ]
TIPE_KINERJA_SKP = [('dpa_opd_biro', 'Kegiatan APBD - DPA'),
                    ('dipa_apbn', 'Kegiatan APBN - DIPA'),
                    ('sotk', 'Kegiatan Tupoksi (Non DPA)'),
                    ('lain_lain', 'Kegiatan Target Pendapatan Daerah'),
                   ]
KATEGORI_KINERJA_SKP = [('program', 'Program'),
                        ('kegiatan', 'Kegiatan'),
                       ]
KATEGORI_INSTANSI = 'SKPD'

PERIODE_BULAN = [('01', 'Januari'), ('02', 'Februari'),
                 ('03', 'Maret'), ('04', 'April'),
                 ('05', 'Mei'), ('06', 'Juni'),
                 ('07', 'Juli'), ('08', 'Agustus'),
                 ('09', 'September'), ('10', 'Oktober'),
                 ('11', 'November'), ('12', 'Desember')
                ]