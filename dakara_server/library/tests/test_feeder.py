from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework import status

from library.tests.base_test import LibraryAPITestCase

UserModel = get_user_model()


class SongFeederListViewTestCase(LibraryAPITestCase):
    url = reverse("library-song-retrieve-list")

    def setUp(self):
        # create a user without any rights
        self.user = self.create_user("TestUser")

        # create a manager
        self.manager = self.create_user("TestManager", library_level=UserModel.MANAGER)

        # create test data
        self.create_test_data()

    def test_get_feeder_song_list(self):
        """Test to get feeder song list for manager."""
        # Login as manager
        self.authenticate(self.manager)

        # Get songs list
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 2)

        # Songs are not sorted
        songs = {
            1: self.song1,
            2: self.song2,
        }
        for song in response.data:
            self.check_song_json(song, songs[song["id"]])

    def test_get_song_list_forbidden(self):
        """Test that normal user cannot have feeder song list."""
        # Login as simple user
        self.authenticate(self.user)

        # Attempte to get songs list
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)


class WorkFeederListViewTestCase(LibraryAPITestCase):
    url = reverse("library-work-retrieve-list")

    def setUp(self):
        # create a user without any rights
        self.user = self.create_user("TestUser")

        # create a manager
        self.manager = self.create_user("TestManager", library_level=UserModel.MANAGER)

        # create test data
        self.create_test_data()

    def test_get_feeder_work_list(self):
        """Test to get feeder work list for manager."""
        # Login as manager
        self.authenticate(self.manager)

        # Get works list
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 3)

        # Songs are not sorted
        works = {
            1: self.work1,
            2: self.work2,
            3: self.work3,
        }
        for work in response.data:
            self.check_work_json(work, works[work["id"]])

    def test_get_work_list_forbidden(self):
        """Test that normal user cannot have feeder work list."""
        # Login as simple user
        self.authenticate(self.user)

        # Attempte to get songs list
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)


class ArtistFeederListViewTestCase(LibraryAPITestCase):
    url = reverse("library-artist-retrieve-list")

    def setUp(self):
        # create a user without any rights
        self.user = self.create_user("TestUser")

        # create a manager
        self.manager = self.create_user("TestManager", library_level=UserModel.MANAGER)

        # create test data
        self.create_test_data()

    def test_get_feeder_artist_list(self):
        """Test to get feeder artist list for manager."""
        # Login as manager
        self.authenticate(self.manager)

        # Get artists list
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 2)

        # Songs are not sorted
        artists = {
            1: self.artist1,
            2: self.artist2,
        }
        for artist in response.data:
            self.check_artist_json(artist, artists[artist["id"]])

    def test_get_artist_list_forbidden(self):
        """Test that normal user cannot have feeder artist list."""
        # Login as simple user
        self.authenticate(self.user)

        # Attempte to get songs list
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
