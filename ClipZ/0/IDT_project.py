import sys
import os
import cv2
import numpy as np
from moviepy.editor import VideoFileClip, vfx, CompositeVideoClip, ImageClip
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QPushButton, QLabel, QVBoxLayout,
                             QHBoxLayout, QFileDialog, QTabWidget, QFormLayout, QLineEdit, QDoubleSpinBox,
                             QSpinBox, QComboBox, QMessageBox)


class VideoEditor:
    def __init__(self, input_path):
        """
        Initialize the VideoEditor with the input video file path.
        """
        self.input_path = input_path
        self.clip = None

    def load_video(self):
        """
        Load the video from the provided file path.
        """
        try:
            self.clip = VideoFileClip(self.input_path)
            print(f"Loaded video: {self.input_path}")
        except Exception as e:
            print(f"Error loading video: {e}")
            self.clip = None

    def crop_video(self, x1, y1, x2, y2):
        """
        Crop the video clip using specified corner coordinates.
        """
        if self.clip is None:
            self.load_video()
            if self.clip is None:
                return
        try:
            self.clip = self.clip.crop(x1=x1, y1=y1, x2=x2, y2=y2)
            print("Cropping applied.")
        except Exception as e:
            print(f"Error cropping video: {e}")

    def trim_video(self, start_time, end_time):
        """
        Trim the video between start_time and end_time (in seconds).
        """
        if self.clip is None:
            self.load_video()
            if self.clip is None:
                return
        try:
            self.clip = self.clip.subclip(start_time, end_time)
            print("Trimming applied.")
        except Exception as e:
            print(f"Error trimming video: {e}")

    def change_playback_speed(self, speed_factor):
        """
        Change the playback speed using the speed_factor.
        """
        if self.clip is None:
            self.load_video()
            if self.clip is None:
                return
        try:
            self.clip = self.clip.fx(vfx.speedx, speed_factor)
            print("Playback speed changed.")
        except Exception as e:
            print(f"Error changing playback speed: {e}")

    def adjust_color(self, factor=1.0):
        """
        Adjust the video brightness by multiplying the color channels.
        """
        if self.clip is None:
            self.load_video()
            if self.clip is None:
                return
        try:
            self.clip = self.clip.fx(vfx.colorx, factor)
            print("Color adjustment applied.")
        except Exception as e:
            print(f"Error adjusting color: {e}")

    def remove_background(self, background_color=(255, 255, 255)):
        """
        A rudimentary background removal by thresholding each frame and replacing
        the background with the specified color.
        """
        if self.clip is None:
            self.load_video()
            if self.clip is None:
                return

        def remove_bg_frame(frame):
            # Convert to BGR for OpenCV processing.
            frame_bgr = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
            # Convert to grayscale and threshold.
            gray = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2GRAY)
            _, mask = cv2.threshold(gray, 200, 255, cv2.THRESH_BINARY)
            # Create a 3-channel mask.
            mask_3d = np.repeat((mask > 0)[:, :, np.newaxis], 3, axis=2)
            # Create the background layer.
            bg_layer = np.full(frame.shape, background_color, dtype=np.uint8)
            # Replace background areas.
            result = np.where(mask_3d, bg_layer, frame)
            return result

        try:
            self.clip = self.clip.fl_image(remove_bg_frame)
            print("Background removal applied.")
        except Exception as e:
            print(f"Error removing background: {e}")

    def add_overlay(self, overlay_path, pos=(0, 0)):
        """
        Superimpose an overlay image (with transparency supported) at the given position.
        """
        if self.clip is None:
            self.load_video()
            if self.clip is None:
                return
        try:
            overlay = ImageClip(overlay_path).set_duration(self.clip.duration).set_pos(pos)
            self.clip = CompositeVideoClip([self.clip, overlay])
            print("Overlay applied.")
        except Exception as e:
            print(f"Error applying overlay: {e}")

    def apply_filter(self, filter_name):
        """
        Apply a video filter. Currently supports 'Black & White' and 'Invert Colors'.
        """
        if self.clip is None:
            self.load_video()
            if self.clip is None:
                return
        try:
            if filter_name == "Black & White":
                self.clip = self.clip.fx(vfx.blackwhite)
                print("Black & White filter applied.")
            elif filter_name == "Invert Colors":
                self.clip = self.clip.fl_image(lambda frame: 255 - frame)
                print("Invert Colors filter applied.")
            else:
                print("No filter applied.")
        except Exception as e:
            print(f"Error applying filter: {e}")

    def apply_transition(self, transition_type, duration):
        """
        Apply a simple transition effect such as fade in or fade out.
        """
        if self.clip is None:
            self.load_video()
            if self.clip is None:
                return
        try:
            if transition_type == "Fade In":
                self.clip = self.clip.fx(vfx.fadein, duration)
                print("Fade In transition applied.")
            elif transition_type == "Fade Out":
                self.clip = self.clip.fx(vfx.fadeout, duration)
                print("Fade Out transition applied.")
            else:
                print("No transition applied.")
        except Exception as e:
            print(f"Error applying transition: {e}")

    def transform_audio(self, volume_factor):
        """
        Adjust the audio volume by the given volume_factor.
        """
        if self.clip is None:
            self.load_video()
            if self.clip is None:
                return
        try:
            self.clip = self.clip.volumex(volume_factor)
            print("Audio transformation applied.")
        except Exception as e:
            print(f"Error transforming audio: {e}")

    def export(self, output_path):
        """
        Export the processed video as an MP4 file using the H.264 codec and AAC audio.
        """
        if self.clip is None:
            print("No video loaded to export.")
            return
        try:
            if not output_path.lower().endswith(".mp4"):
                output_path += ".mp4"
            self.clip.write_videofile(output_path, codec="libx264", audio_codec="aac")
            print(f"Video exported to {output_path}")
        except Exception as e:
            print(f"Error exporting video: {e}")

    def close(self):
        """
        Close the video clip to release resources.
        """
        if self.clip:
            self.clip.close()


class VideoEditorGUI(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PyQt Video Editor")
        self.setMinimumSize(800, 600)
        self.video_editor = None
        self.input_video_path = ""
        self.output_video_path = ""
        self.initUI()

    def initUI(self):
        # Main widget and layout.
        central_widget = QWidget()
        main_layout = QVBoxLayout()

        # Video file selection area.
        file_layout = QHBoxLayout()
        self.load_button = QPushButton("Open Video")
        self.load_button.clicked.connect(self.open_video_file)
        self.file_label = QLabel("No video selected")
        file_layout.addWidget(self.load_button)
        file_layout.addWidget(self.file_label)
        main_layout.addLayout(file_layout)

        # Tabs for various editing functionalities.
        self.tabs = QTabWidget()
        self.tabs.addTab(self.basic_editing_tab(), "Basic Editing")
        self.tabs.addTab(self.effects_tab(), "Effects")
        self.tabs.addTab(self.overlay_tab(), "Overlay")
        self.tabs.addTab(self.filter_tab(), "Filter")
        self.tabs.addTab(self.transition_tab(), "Transition")
        self.tabs.addTab(self.audio_tab(), "Audio")
        main_layout.addWidget(self.tabs)

        # Export video button.
        export_layout = QHBoxLayout()
        self.export_button = QPushButton("Export Video")
        self.export_button.clicked.connect(self.export_video)
        export_layout.addWidget(self.export_button)
        main_layout.addLayout(export_layout)

        central_widget.setLayout(main_layout)
        self.setCentralWidget(central_widget)

    def basic_editing_tab(self):
        widget = QWidget()
        layout = QFormLayout()

        # Crop input fields.
        self.crop_x1 = QSpinBox(); self.crop_x1.setMaximum(10000)
        self.crop_y1 = QSpinBox(); self.crop_y1.setMaximum(10000)
        self.crop_x2 = QSpinBox(); self.crop_x2.setMaximum(10000)
        self.crop_y2 = QSpinBox(); self.crop_y2.setMaximum(10000)
        layout.addRow("Crop X1:", self.crop_x1)
        layout.addRow("Crop Y1:", self.crop_y1)
        layout.addRow("Crop X2:", self.crop_x2)
        layout.addRow("Crop Y2:", self.crop_y2)

        # Trim input fields (in seconds).
        self.trim_start = QDoubleSpinBox(); self.trim_start.setMaximum(10000); self.trim_start.setDecimals(2)
        self.trim_end = QDoubleSpinBox(); self.trim_end.setMaximum(10000); self.trim_end.setDecimals(2)
        layout.addRow("Trim Start (secs):", self.trim_start)
        layout.addRow("Trim End (secs):", self.trim_end)

        widget.setLayout(layout)
        return widget

    def effects_tab(self):
        widget = QWidget()
        layout = QFormLayout()

        # Playback speed control.
        self.playback_speed = QDoubleSpinBox()
        self.playback_speed.setMinimum(0.1)
        self.playback_speed.setValue(1.0)
        self.playback_speed.setSingleStep(0.1)
        layout.addRow("Playback Speed Factor:", self.playback_speed)

        # Color brightness control.
        self.color_factor = QDoubleSpinBox()
        self.color_factor.setMinimum(0.1)
        self.color_factor.setValue(1.0)
        self.color_factor.setSingleStep(0.1)
        layout.addRow("Color Brightness Factor:", self.color_factor)

        # Option to remove background.
        self.remove_bg_combo = QComboBox()
        self.remove_bg_combo.addItems(["No", "Yes"])
        layout.addRow("Remove Background?", self.remove_bg_combo)

        widget.setLayout(layout)
        return widget

    def overlay_tab(self):
        widget = QWidget()
        layout = QFormLayout()

        # Overlay image file selection.
        self.overlay_path_edit = QLineEdit()
        self.overlay_browse_button = QPushButton("Browse")
        self.overlay_browse_button.clicked.connect(self.browse_overlay)
        overlay_file_layout = QHBoxLayout()
        overlay_file_layout.addWidget(self.overlay_path_edit)
        overlay_file_layout.addWidget(self.overlay_browse_button)
        layout.addRow("Overlay Image Path:", overlay_file_layout)

        # Overlay position.
        self.overlay_pos_x = QSpinBox(); self.overlay_pos_x.setMaximum(10000)
        self.overlay_pos_y = QSpinBox(); self.overlay_pos_y.setMaximum(10000)
        layout.addRow("Overlay Position X:", self.overlay_pos_x)
        layout.addRow("Overlay Position Y:", self.overlay_pos_y)

        widget.setLayout(layout)
        return widget

    def filter_tab(self):
        widget = QWidget()
        layout = QFormLayout()
        self.filter_combo = QComboBox()
        self.filter_combo.addItems(["None", "Black & White", "Invert Colors"])
        layout.addRow("Select Filter:", self.filter_combo)
        widget.setLayout(layout)
        return widget

    def transition_tab(self):
        widget = QWidget()
        layout = QFormLayout()
        self.transition_combo = QComboBox()
        self.transition_combo.addItems(["None", "Fade In", "Fade Out"])
        layout.addRow("Select Transition:", self.transition_combo)
        self.transition_duration = QDoubleSpinBox()
        self.transition_duration.setMinimum(0.1)
        self.transition_duration.setValue(1.0)
        self.transition_duration.setSingleStep(0.1)
        layout.addRow("Transition Duration (secs):", self.transition_duration)
        widget.setLayout(layout)
        return widget

    def audio_tab(self):
        widget = QWidget()
        layout = QFormLayout()
        self.audio_volume = QDoubleSpinBox()
        self.audio_volume.setMinimum(0.0)
        self.audio_volume.setValue(1.0)
        self.audio_volume.setSingleStep(0.1)
        layout.addRow("Audio Volume Factor:", self.audio_volume)
        widget.setLayout(layout)
        return widget

    def open_video_file(self):
        file_name, _ = QFileDialog.getOpenFileName(
            self, "Open Video File", "", "Video Files (*.mp4 *.avi *.mov *.mkv)"
        )
        if file_name:
            self.input_video_path = file_name
            self.file_label.setText(os.path.basename(file_name))
            self.video_editor = VideoEditor(self.input_video_path)
            self.video_editor.load_video()

    def browse_overlay(self):
        file_name, _ = QFileDialog.getOpenFileName(
            self, "Open Overlay Image", "", "Image Files (*.png *.jpg *.jpeg)"
        )
        if file_name:
            self.overlay_path_edit.setText(file_name)

    def export_video(self):
        if not self.video_editor:
            QMessageBox.warning(self, "Warning", "Please load a video first.")
            return

        # Apply Basic Editing: cropping and trimming.
        try:
            crop_x1 = self.crop_x1.value()
            crop_y1 = self.crop_y1.value()
            crop_x2 = self.crop_x2.value()
            crop_y2 = self.crop_y2.value()
            if crop_x2 > crop_x1 and crop_y2 > crop_y1:
                self.video_editor.crop_video(crop_x1, crop_y1, crop_x2, crop_y2)
        except Exception as e:
            print("Error in cropping:", e)

        try:
            trim_start = self.trim_start.value()
            trim_end = self.trim_end.value()
            if trim_end > trim_start:
                self.video_editor.trim_video(trim_start, trim_end)
        except Exception as e:
            print("Error in trimming:", e)

        # Apply Effects: playback speed and color brightness.
        try:
            speed_factor = self.playback_speed.value()
            self.video_editor.change_playback_speed(speed_factor)
        except Exception as e:
            print("Error changing playback speed:", e)

        try:
            color_factor = self.color_factor.value()
            self.video_editor.adjust_color(color_factor)
        except Exception as e:
            print("Error adjusting color:", e)

        # Remove background if requested.
        if self.remove_bg_combo.currentText() == "Yes":
            self.video_editor.remove_background()

        # Add overlay if an overlay image is provided.
        overlay_path = self.overlay_path_edit.text().strip()
        if overlay_path:
            pos = (self.overlay_pos_x.value(), self.overlay_pos_y.value())
            self.video_editor.add_overlay(overlay_path, pos)

        # Apply video filter if selected.
        filter_name = self.filter_combo.currentText()
        if filter_name != "None":
            self.video_editor.apply_filter(filter_name)

        # Apply transition effect if selected.
        transition_type = self.transition_combo.currentText()
        if transition_type != "None":
            duration = self.transition_duration.value()
            self.video_editor.apply_transition(transition_type, duration)

        # Transform audio (audio volume change).
        try:
            volume_factor = self.audio_volume.value()
            self.video_editor.transform_audio(volume_factor)
        except Exception as e:
            print("Error transforming audio:", e)

        # Choose output file and export.
        output_file, _ = QFileDialog.getSaveFileName(
            self, "Save Video As", "", "MP4 Files (*.mp4)"
        )
        if output_file:
            self.video_editor.export(output_file)
            QMessageBox.information(self, "Export Completed", "The video has been exported successfully.")
        else:
            QMessageBox.warning(self, "Output Error", "No output file was specified.")

    def closeEvent(self, event):
        if self.video_editor:
            self.video_editor.close()
        event.accept()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = VideoEditorGUI()
    window.show()
    sys.exit(app.exec_())
