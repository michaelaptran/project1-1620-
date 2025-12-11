from PyQt6.QtGui import QPixmap
from PyQt6.QtWidgets import *
from gui import *
import os




class Television(QMainWindow, Ui_MainWindow):
    MIN_VOLUME: int = 0
    MAX_VOLUME: int = 2
    MIN_CHANNEL: int = 0
    MAX_CHANNEL: int = 9

    def __init__(self) -> None:
        """
        Function to initialize the television and stepup the button clicks
        :return: None
        """
        super().__init__()
        self.setupUi(self)


        self.__status = False
        self.__muted = False
        self.__volume: int = Television.MIN_VOLUME
        self.__channel: int = Television.MIN_CHANNEL

        self.button_power.clicked.connect(self.power)
        self.button_mute.clicked.connect(self.mute)
        self.button_channeldown.clicked.connect(self.channel_down)
        self.button_channelup.clicked.connect(self.channel_up)
        self.button_1.clicked.connect(lambda _, ch=1: self.channel_select(ch)) #Looked up online on how to pass an argument to the function when pressed
        self.button_2.clicked.connect(lambda _, ch=2: self.channel_select(ch))
        self.button_3.clicked.connect(lambda _, ch=3: self.channel_select(ch))
        self.button_4.clicked.connect(lambda _, ch=4: self.channel_select(ch))
        self.button_5.clicked.connect(lambda _, ch=5: self.channel_select(ch))
        self.button_6.clicked.connect(lambda _, ch=6: self.channel_select(ch))
        self.button_7.clicked.connect(lambda _, ch=7: self.channel_select(ch))
        self.button_8.clicked.connect(lambda _, ch=8: self.channel_select(ch))
        self.button_9.clicked.connect(lambda _, ch=9: self.channel_select(ch))
        self.button_volumedown.clicked.connect(self.volume_down)
        self.button_volumeup.clicked.connect(self.volume_up)
        self.slider_volume.setMinimum(Television.MIN_VOLUME)
        self.slider_volume.setMaximum(Television.MAX_VOLUME)
        self.slider_volume.setValue(self.__volume)
        self.slider_volume.valueChanged.connect(self.volume_slider_change)


    def power(self) -> None:
        """
        Turns on and off the television
        :return: None

        """
        if self.__status is False:
            self.__status = True
            self.label_power.setText('Power On')
        else:
            self.__status = False
            self.label_power.setText('Power Off')



    def mute(self) -> None:
        """
        Mute and unmutes the volume of the television and disables the volume buttons and sliders based on mute status
        :return: None
        """
        if self.__status is True:
            if self.__muted is True:
                self.__muted = False
                self.label_mute.setText('Mute: Off')
                self.label_volumenumber.setText(f'Volume : {self.__volume}')
                self.button_volumeup.setEnabled(True)
                self.button_volumedown.setEnabled(True)
                self.slider_volume.setEnabled(True)
            else:
                self.__muted = True
                self.label_mute.setText('Mute: On')
                self.label_volumenumber.setText(f'Volume : 0')
                self.button_volumeup.setEnabled(False)
                self.button_volumedown.setEnabled(False)
                self.slider_volume.setEnabled(False)

    def channel_select(self, number: int) -> None:
        """
        Change the television channel based on a number button press
        :param number: The channel number selected (1-9)
        :return: None
        """
        if not self.__status:
            self.label_error.setText("Please turn on the TV.")
            return

        channel_number = number

        try:
            int_channel = int(channel_number)
            if self.__status is True:
                if int_channel < Television.MIN_CHANNEL or int_channel > Television.MAX_CHANNEL:
                    raise ValueError("Invalid channel number")

                self.__channel = int_channel
                self.label_channelnumber.setText(f'Channel : {int_channel}')
                self.channel_image()
                self.label_error.clear()
        except ValueError:
            return self.label_error.setText('Please enter a valid channel number')


    def channel_up(self) -> None:
        """
        Function to change the channel of the television up by 1
        :return: None
        """
        if self.__status is True:
            self.label_error.clear()
            if self.__channel < Television.MAX_CHANNEL:
                self.__channel += 1
                self.label_channelnumber.setText(f'Channel : {self.__channel}')
            else:
                self.__channel = Television.MIN_CHANNEL
                self.label_channelnumber.setText(f'Channel : {self.__channel}')

            self.channel_image()

    def channel_down(self) -> None:
        """
        Function to change the channel of the television down by 1
        :return: None
        """
        if self.__status is True:
            self.label_error.clear()
            if self.__channel > Television.MIN_CHANNEL:
                self.__channel -= 1
                self.label_channelnumber.setText(f'Channel : {self.__channel}')
            else:
                self.__channel = Television.MAX_CHANNEL
                self.label_channelnumber.setText(f'Channel : {self.__channel}')

            self.channel_image()

    def channel_image(self) -> None: #Used AI to help find the pathing to my channel images using os module and the QPixmap
        """
        Update the channel image based on current channel

        Loads the .png from the 'channel images' folder.
        :return: None
        """
        channel = self.__channel
        base_dir = os.path.dirname(os.path.abspath(__file__))
        image_folder = os.path.join(base_dir, "channel images")
        image_path = os.path.join(image_folder, f'channel{channel}.png')
        pixmap = QPixmap(image_path)
        self.image_channel.setPixmap(pixmap)
        self.image_channel.setScaledContents(True)



    def volume_up(self) -> None:
        """
        Function to change the volume of the television up by 1
        :return: None
        """
        if self.__status is True:
            self.label_error.clear()
            self.__muted = False
            self.label_mute.setText('Mute: Off')
            if self.__volume < Television.MAX_VOLUME:
                self.__volume += 1
                self.slider_volume.setValue(self.__volume)
                self.label_volumenumber.setText(f'Volume : {self.__volume}')

    def volume_down(self) -> None:
        """
        Function to change the volume of the television down by 1
        :return: None
        """
        if self.__status is True:
            self.label_error.clear()
            self.__muted = False
            self.label_mute.setText('Mute: Off')
            if self.__volume > Television.MIN_VOLUME:
                self.__volume -= 1
                self.slider_volume.setValue(self.__volume)
                self.label_volumenumber.setText(f'Volume : {self.__volume}')

    def volume_slider_change(self, new_volume: int) -> None:
        """
        Updates the volume when the slider is moved

        :param new_volume:the volume that you get from the slider after you move it.
        :return: None
        """
        if self.__status is True:
            self.label_error.clear()
            self.__volume = new_volume

            self.__muted = False
            self.label_mute.setText('Mute: Off')
            self.label_volumenumber.setText(f'Volume : {new_volume}')

    def __str__(self) -> str:
        """
        Function to display the television status, channel and volume

        :return: Displays power status, channel and volume muted and non muted
        """
        if self.__muted is True:
            return f'Power = {self.__status}, Channel = {self.__channel}, Volume = {Television.MIN_VOLUME}'
        else:
            return f'Power = {self.__status}, Channel = {self.__channel}, Volume = {self.__volume}'