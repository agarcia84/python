class Television:
    MIN_VOLUME = 0
    MAX_VOLUME = 2
    MAX_CHANNEL = 3
    MIN_CHANNEL = 0

    def __init__(self) -> None:
        """
        this is the default television settings
        """
        self.__muted = False
        self.__volume = Television.MIN_VOLUME
        self.__status = False
        self.__channel = Television.MIN_CHANNEL

    def power(self) -> None:
        """
        this will turn the television on and off with the power button
        """

        if not self.__status:
            self.__status = True
        elif self.__status:
            self.__status = False

    def mute(self) -> None:
        """
         This will switch between on and off with the mute button
        """

        if self.__status:
            self.__muted = not self.__muted

    def channel_up(self) -> None:
        """
        this will switch up a channel by 1
        """

        if self.__status:
            if self.__channel < Television.MAX_CHANNEL:
                self.__channel += 1
            else:
                self.__channel = Television.MIN_CHANNEL

    def channel_down(self) -> None:
        """
        this will switch down a channel by 1
        """

        if self.__status:
            if self.__channel > Television.MIN_CHANNEL:
                self.__channel -= 1
            else:
                self.__channel = Television.MAX_CHANNEL

    def volume_up(self) -> None:
        """
        This will turn up the volume by 1 and turn off muted if necessary
        """

        if self.__status:
            self.__muted = False
            if self.__volume < Television.MAX_VOLUME:
                self.__volume += 1

    def volume_down(self) -> None:
        """
        This will function will turn off muted if necessary and turn down the volume by 1
        """

        if self.__status:
            self.__muted = False
            if self.__volume > Television.MIN_VOLUME:
                self.__volume -= 1

    def __str__(self) -> str:
        """
        This will return the current condition of the television
        :return: the power, channel and volume number
        """

        if self.__muted:
            return f'Power = {self.__status}, Channel = {self.__channel}, Volume = {Television.MIN_VOLUME}'
        else:
            return f'Power = {self.__status}, Channel = {self.__channel}, Volume = {self.__volume}'