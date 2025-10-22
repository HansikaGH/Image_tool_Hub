import streamlit as st
from PyPDF2 import PdfMerger, PdfReader, PdfWriter
from pdf2image import convert_from_bytes
from PIL import Image
import io

st.set_page_config(page_title="PDF Tools Hub", layout="wide")

st.title("📂 PDF Tools Hub")
tabs = st.tabs(["📎 PDF Merger", "✂ PDF Splitter", "🖼 PDF to Images", "📄 Images to PDF", "📉 Image Compressor"])

# PDF Merger 
with tabs[0]:
    st.header("📎 Merge PDFs")
    uploaded_files = st.file_uploader(
        "📥 Drag & Drop or Browse PDFs to Merge",
        type="pdf", accept_multiple_files=True
    )
    if uploaded_files and st.button("Merge PDFs"):
        merger = PdfMerger()
        for pdf in uploaded_files:
            merger.append(pdf)
        merged_pdf = io.BytesIO()
        merger.write(merged_pdf)
        merger.close()
        merged_pdf.seek(0)
        st.download_button("⬇ Download Merged PDF", merged_pdf, "merged.pdf", "application/pdf")

#PDF Splitter 
with tabs[1]:
    st.header("✂ Split PDF")
    uploaded_file = st.file_uploader(
        "📥 Drag & Drop or Browse PDF to Split",
        type="pdf", key="split_pdf"
    )
    if uploaded_file:
        pdf_reader = PdfReader(uploaded_file)
        total_pages = len(pdf_reader.pages)
        start = st.number_input("Start Page", 1, total_pages, 1)
        end = st.number_input("End Page", 1, total_pages, total_pages)
        if st.button("Split PDF"):
            writer = PdfWriter()
            for i in range(start - 1, end):
                writer.add_page(pdf_reader.pages[i])
            split_pdf = io.BytesIO()
            writer.write(split_pdf)
            split_pdf.seek(0)
            st.download_button("⬇ Download Split PDF", split_pdf, "split.pdf", "application/pdf")

#PDF to Images
with tabs[2]:
    st.header("🖼 Convert PDF to Images")
    uploaded_pdf = st.file_uploader(
        "📥 Drag & Drop or Browse PDF to Convert to Images",
        type="pdf", key="pdf_to_img"
    )

    if uploaded_pdf:
        pdf_bytes = uploaded_pdf.read()  # Store bytes in a variable
        if st.button("Convert to Images"):
            try:
                images = convert_from_bytes(pdf_bytes)
                for i, img in enumerate(images):
                    img_io = io.BytesIO()
                    img.save(img_io, format="PNG")
                    img_io.seek(0)

                    # Show preview & download
                    st.image(img, caption=f"Page {i+1}", use_container_width=True)
                    st.download_button(
                        label=f"⬇ Download Page {i+1}",
                        data=img_io,
                        file_name=f"page_{i+1}.png",
                        mime="image/png"
                    )

            except Exception as e:
                st.error(f"❌ Error converting PDF: {e}")
                st.info("Make sure Poppler is installed. On Windows: `choco install poppler`")

# Images to PDF 
with tabs[3]:
    st.header("📄 Convert Images to PDF")
    uploaded_imgs = st.file_uploader(
        "📥 Drag & Drop or Browse Images to Convert",
        type=["png", "jpg", "jpeg"], accept_multiple_files=True
    )
    if uploaded_imgs and st.button("Convert to PDF"):
        img_list = []
        for img_file in uploaded_imgs:
            img = Image.open(img_file).convert("RGB")
            img_list.append(img)
        pdf_io = io.BytesIO()
        img_list[0].save(pdf_io, format="PDF", save_all=True, append_images=img_list[1:])
        pdf_io.seek(0)
        st.download_button("⬇ Download PDF", pdf_io, "images.pdf", "application/pdf")

#Image Compressor
with tabs[4]:
    st.header("📉 Image Compressor")
    uploaded_image = st.file_uploader(
        "📥 Drag & Drop or Browse Image to Compress",
        type=["png", "jpg", "jpeg"], key="compress_img"
    )
    quality = st.selectbox(
        "Select Compression Quality",
        ["High (80%)", "Medium (60%)", "Low (40%)"]
    )
    quality_map = {"High (80%)": 80, "Medium (60%)": 60, "Low (40%)": 40}

    if uploaded_image and st.button("Compress Image"):
        img = Image.open(uploaded_image)
        img_io = io.BytesIO()
        img.save(img_io, format="JPEG", quality=quality_map[quality], optimize=True)
        img_io.seek(0)
        st.image(img, caption="Compressed Image Preview")
        st.download_button("⬇ Download Compressed Image", img_io, "compressed.jpg", "image/jpeg")
