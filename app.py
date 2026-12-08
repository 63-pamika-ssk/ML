from pathlib import Path
import io
import json
import numpy as np
import pandas as pd
import streamlit as st
from PIL import Image, ImageOps

from design import (
    CSS, hero, about, identify, species,
    performance, footer, CLASSES, META,
    NAMES, ROOT
)

st.set_page_config(
    page_title="ReefSnap AI",
    page_icon="🐠",
    layout="wide"
)

# Apply website CSS
st.html("<style>" + CSS + "</style>")

st.html("""
<style>

/* Hide broken upload icon */
[data-testid="stFileUploaderDropzone"] button
[data-testid="stIconMaterial"] {
    display: none !important;
}

/* Fix upload button typography */
[data-testid="stFileUploaderDropzone"] button {
    font-family: 'DM Sans', 'Noto Sans Thai', sans-serif !important;
    min-width: 110px !important;
    white-space: nowrap !important;
    padding: 10px 18px !important;
}

</style>
""")

@st.cache_resource
def load_model():
    import tensorflow as tf

    return tf.keras.models.load_model(
        ROOT / "models/reef_model.keras",
        compile=False
    )


def predict(img):
    crop = ImageOps.fit(
        ImageOps.exif_transpose(img).convert("RGB"),
        tuple(META["image_size"]),
        method=Image.Resampling.LANCZOS
    )

    scores = np.asarray(
        load_model()(
            np.asarray(crop, dtype=np.float32)[None, ...],
            training=False
        )
    )[0]

    if scores.shape != (len(CLASSES),):
        raise ValueError(
            "Model output does not match class mapping"
        )

    return crop, scores


# Home, About and Identify sections
for block in [hero(), about(), identify()]:
    st.html(block)


# Image classification
left, right = st.columns(2)

with left:
    uploaded = st.file_uploader(
        "Choose a fish photo",
        type=["jpg", "jpeg", "png", "webp"]
    )

    img = None

    if uploaded:
        try:
            if uploaded.size > 10 * 1024 * 1024:
                raise ValueError(
                    "กรุณาใช้ไฟล์ไม่เกิน 10 MB"
                )

            img = Image.open(
                io.BytesIO(uploaded.getvalue())
            )

            if img.width * img.height > 25_000_000:
                raise ValueError(
                    "ภาพมีขนาดใหญ่เกินไป"
                )

            img = ImageOps.exif_transpose(
                img
            ).convert("RGB")

            st.image(
                img,
                caption="Uploaded image",
                use_container_width=True
            )

        except Exception as e:
            img = None
            st.error(str(e))

    run = st.button(
        "Analyze fish ↗",
        type="primary",
        disabled=img is None,
        use_container_width=True
    )


with right:
    st.html('<div style="height: 35px;"></div>')
    if run and img is not None:
        try:
            with st.spinner("กำลังวิเคราะห์ภาพ..."):
                crop, scores = predict(img)

            order = np.argsort(scores)[::-1]
            k = CLASSES[int(order[0])]
            confidence = float(scores[order[0]])

            st.subheader(NAMES[k])

            st.write(
                "*" + k.replace("_", " ").capitalize() + "*"
            )

            st.metric(
                "Model confidence",
                f"{confidence:.2%}"
            )

            if confidence < 0.7:
                st.warning(
                    "คะแนนความมั่นใจต่ำ ควรลองภาพใหม่"
                )

            for i in order[:3]:
                st.write(
                    f"{NAMES[CLASSES[int(i)]]}"
                    f" — {scores[i]:.2%}"
                )

                st.progress(
                    float(np.clip(scores[i], 0, 1))
                )

        except Exception as e:
            st.error(
                f"ไม่สามารถประมวลผลภาพได้: {e}"
            )

    else:
        st.info(
            "ผลการจำแนกและ Top 3 predictions จะแสดงที่นี่"
        )

    st.caption(
        "Confidence เป็นคะแนน Softmax "
        "ไม่ใช่การรับประกันความถูกต้อง "
        "ภาพนอก 8 ชนิดอาจถูกจำแนกผิดได้"
    )


# Species Explorer
st.html(species())


# Model Performance
st.html(performance())

a, b, c = st.columns(3)

a.metric(
    "Test accuracy",
    f"{META['test_accuracy']:.2%}"
)

b.metric(
    "Macro F1",
    f"{META['f1_macro']:.2%}"
)

c.metric(
    "Test loss",
    f"{META['test_loss']:.4f}"
)

v = pd.read_csv(
    ROOT / "results/final_validation_comparison.csv"
)

t = pd.read_csv(
    ROOT / "results/final_test_results.csv"
)

table = v.merge(
    t.drop(columns=["Model"]),
    on="Experiment",
    validate="one_to_one"
)

st.bar_chart(
    table.set_index("Experiment")[
        [
            "Validation Accuracy (%)",
            "Test Accuracy (%)"
        ]
    ]
)

st.dataframe(
    table.round(4),
    hide_index=True,
    use_container_width=True
)

with st.expander("Confusion Matrix and F1-score"):
    st.image(
        str(ROOT / "results/EXP05_confusion_matrix.png")
    )

    st.image(
        str(ROOT / "results/f1_by_species.png")
    )


# Footer
st.html(footer())
