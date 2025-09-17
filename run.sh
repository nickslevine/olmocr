python -m olmocr.pipeline \
  ./localworkspace_ia_random --markdown\
  --pdfs $(python pdfs-to-complete.py)\
  --data-parallel-size 4\
  --max_page_error_rate 1.0
