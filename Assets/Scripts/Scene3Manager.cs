using TMPro;
using UnityEngine;
using System.Collections;
using UnityEngine.SceneManagement;

public class Scene3Manager : MonoBehaviour
{
    [Header("Backgrounds")]
    public GameObject rohanUsingLaptop;
    public GameObject rohanTryingToFindGame;
    public GameObject rohanFoundTheGame;
    public GameObject rohanDownloadingGame;
    public GameObject rohanInsertingPendrive;

    [Header("Dialogue")]
    public TextMeshProUGUI dialogueText;

    [Header("Fade")]
    public GameObject fadePanel;

    // Next scene name
    private string nextSceneName = "Ch2_scene4";

    private int currentStep = 0;
    private bool isTransitioning = false;

    private void Start()
    {
        if (fadePanel != null)
            fadePanel.SetActive(false);

        ShowStep(0);
    }

    private void Update()
    {
        if (isTransitioning)
            return;

        if (Input.GetKeyDown(KeyCode.W))
        {
            PreviousStep();
        }
        else if (Input.GetKeyDown(KeyCode.E))
        {
            NextStep();
        }
    }

    private void NextStep()
    {
        if (currentStep < 6)
        {
            currentStep++;
            ShowStep(currentStep);
        }
        else
        {
            StartCoroutine(FadeToBlack());
        }
    }

    private void PreviousStep()
    {
        if (currentStep <= 0)
            return;

        currentStep--;
        ShowStep(currentStep);
    }

    private void ShowStep(int step)
    {
        switch (step)
        {
            case 0:
                ShowBackground(rohanUsingLaptop);

                dialogueText.text =
                    "<i>Rohan is working on his laptop searching for the newly launched game the GTA Fan Andreas… Since the game is newly launched and a high end game it is quite expensive Rohan cant purchase the game so he is looking for a cracked version of the game for him so that he can download and play the game for free.</i>";
                break;

            case 1:
                ShowBackground(rohanTryingToFindGame);

                dialogueText.text =
                    "Rohan: Ahh damnn this game is very difficult to find dang it.. I have nearly searched all websites all are selling the game one one is giving it for free….. Hang on a second this link looks interesting";
                break;

            case 2:
                ShowBackground(rohanFoundTheGame);

                dialogueText.text =
                    "<i>Rohan finally finds the game on the link he thinks is interesting and decides to download it… Rohan downloads and installs the game and tries playing it.</i>";
                break;

            case 3:
                ShowBackground(rohanFoundTheGame);

                dialogueText.text =
                    "Rohan: Ganpati Bappa Moryaaa!!! Hope it works\nYayyyyy the game is working.. Finally I have the latest and the best game in the world Gta Fan Andreas";
                break;

            case 4:
                ShowBackground(rohanDownloadingGame);

                dialogueText.text =
                    "<i>Rohan downloads and installs the GTA Fan Andreas from a third party website and plays it he notices that his laptop is working slow after that installation.</i>";
                break;

            case 5:
                ShowBackground(rohanTryingToFindGame);

                dialogueText.text =
                    "Rohan: Ahh dammnn My laptop is damnn sloww… Ahh maybe because it is a new game and its requirements are high….Ahh I Forgot I have to give this game to Raj also let me put this in pendrive and go to his home";
                break;

            case 6:
                ShowBackground(rohanInsertingPendrive);

                dialogueText.text =
                    "<i>Rohan puts the game files and folder into a pendrive and goes to Raj's home.</i>";
                break;
        }
    }

    private void ShowBackground(GameObject backgroundToShow)
    {
        if (rohanUsingLaptop != null)
            rohanUsingLaptop.SetActive(false);

        if (rohanTryingToFindGame != null)
            rohanTryingToFindGame.SetActive(false);

        if (rohanFoundTheGame != null)
            rohanFoundTheGame.SetActive(false);

        if (rohanDownloadingGame != null)
            rohanDownloadingGame.SetActive(false);

        if (rohanInsertingPendrive != null)
            rohanInsertingPendrive.SetActive(false);

        if (backgroundToShow != null)
            backgroundToShow.SetActive(true);
        else
            Debug.LogError("A background is not assigned in Scene3Manager.");
    }

    private IEnumerator FadeToBlack()
    {
        isTransitioning = true;

        if (fadePanel == null)
        {
            Debug.LogError("Fade Panel is not assigned in Scene3Manager.");
            isTransitioning = false;
            yield break;
        }

        fadePanel.SetActive(true);

        CanvasGroup canvasGroup = fadePanel.GetComponent<CanvasGroup>();

        if (canvasGroup == null)
            canvasGroup = fadePanel.AddComponent<CanvasGroup>();

        canvasGroup.alpha = 0f;

        float duration = 1f;
        float time = 0f;

        while (time < duration)
        {
            time += Time.deltaTime;
            canvasGroup.alpha = Mathf.Lerp(0f, 1f, time / duration);
            yield return null;
        }

        canvasGroup.alpha = 1f;

        SceneManager.LoadScene(nextSceneName);
    }
}