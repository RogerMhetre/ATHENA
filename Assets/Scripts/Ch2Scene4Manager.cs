using System.Collections;
using TMPro;
using UnityEngine;
using UnityEngine.SceneManagement;

public class Ch2Scene4Manager : MonoBehaviour
{
    [Header("Dialogue UI")]
    public TMP_Text dialogueText;
    public GameObject fadePanel;
    public MissionLauncher missionLauncher;

    [Header("Mission Button")]
    public GameObject startMissionButton;

    [Header("Backgrounds")]
    public GameObject scene4BG;
    public GameObject bedroomBG;
    public GameObject pendriveInserting;
    public GameObject rajRohanHappy;
    public GameObject rajRohanTerrified;

    [Header("Rohan Sprites")]
    public GameObject rohanNormal;
    public GameObject rohanTalking;
    public GameObject rohanHoldingPendrive;

    [Header("Raj Sprites")]
    public GameObject rajNormal;
    public GameObject rajTalking;
    public GameObject rajHappy;

    [Header("Scene Transition")]
    public string nextSceneName = "Ch2_scene5";
    public float fadeDuration = 0.7f;

    private int dialogueIndex = 0;
    private CanvasGroup fadeCanvasGroup;

    private bool missionStarted = false;
    private bool missionCompleted = false;
    private bool isLoadingScene = false;

    private Coroutine terrifiedSceneCoroutine;

    void Start()
    {
        if (fadePanel != null)
        {
            fadeCanvasGroup = fadePanel.GetComponent<CanvasGroup>();

            if (fadeCanvasGroup == null)
                fadeCanvasGroup = fadePanel.AddComponent<CanvasGroup>();

            fadeCanvasGroup.alpha = 0f;
            fadeCanvasGroup.blocksRaycasts = false;
            fadePanel.SetActive(true);
        }
        else
        {
            Debug.LogError("Fade Panel is not assigned!");
        }

        if (startMissionButton != null)
            startMissionButton.SetActive(false);
        else
            Debug.LogError("Start Mission Button is not assigned!");

        ResetSceneVisuals();

        if (scene4BG != null)
            scene4BG.SetActive(true);

        if (dialogueText != null)
        {
            dialogueText.text = "Namaste Aunty!! Is User home?";
        }
        else
        {
            Debug.LogError("Dialogue Text is not assigned!");
        }
    }

    void Update()
    {
        if (isLoadingScene || missionStarted)
            return;

        // W = previous dialogue
        if (Input.GetKeyDown(KeyCode.W))
        {
            // Do not rewind after the mission has completed.
            if (missionCompleted)
                return;

            PreviousDialogue();
            return;
        }

        // E = next dialogue
        if (Input.GetKeyDown(KeyCode.E))
        {
            // After the Python mission completes, E loads the next scene.
            if (missionCompleted)
            {
                LoadNextScene();
                return;
            }

            // Wait for the player to click Start Mission.
            if (startMissionButton != null &&
                startMissionButton.activeSelf)
                return;

            NextDialogue();
        }
    }

    void NextDialogue()
    {
        if (dialogueText == null)
            return;

        if (dialogueIndex >= 14)
            return;

        dialogueIndex++;

        DisplayDialogue(dialogueIndex, true);
    }

    void PreviousDialogue()
    {
        if (dialogueIndex <= 0)
            return;

        // Stop the scene transition effect if the player rewinds.
        if (terrifiedSceneCoroutine != null)
        {
            StopCoroutine(terrifiedSceneCoroutine);
            terrifiedSceneCoroutine = null;
        }

        // Restore the fade panel to its normal state.
        if (fadeCanvasGroup != null)
        {
            fadeCanvasGroup.alpha = 0f;
            fadeCanvasGroup.blocksRaycasts = false;
        }

        dialogueIndex--;

        DisplayDialogue(dialogueIndex, false);
    }

    void DisplayDialogue(int step, bool playEffects)
    {
        if (dialogueText == null)
            return;

        if (startMissionButton != null)
            startMissionButton.SetActive(false);

        ResetSceneVisuals();

        switch (step)
        {
            case 0:
                if (scene4BG != null)
                    scene4BG.SetActive(true);

                dialogueText.text = "Namaste Aunty!! Is User home?";
                break;

            case 1:
                if (scene4BG != null)
                    scene4BG.SetActive(true);

                dialogueText.text =
                    "Raj's Mom: Namaste Betaa!! User is in his room. Go and meet him.";
                break;

            case 2:
                if (scene4BG != null)
                    scene4BG.SetActive(true);

                dialogueText.text =
                    "Rohan: Sure Aunty.... Thank you!";
                break;

            case 3:
                if (bedroomBG != null)
                    bedroomBG.SetActive(true);

                if (rohanNormal != null)
                    rohanNormal.SetActive(true);

                if (rajNormal != null)
                    rajNormal.SetActive(true);

                dialogueText.text = "";
                break;

            case 4:
                if (bedroomBG != null)
                    bedroomBG.SetActive(true);

                if (rohanTalking != null)
                    rohanTalking.SetActive(true);

                if (rajNormal != null)
                    rajNormal.SetActive(true);

                dialogueText.text =
                    "Rohan: Heyyy broooo, look what I broughtttt for youuuu!";
                break;

            case 5:
                if (bedroomBG != null)
                    bedroomBG.SetActive(true);

                if (rohanNormal != null)
                    rohanNormal.SetActive(true);

                if (rajTalking != null)
                    rajTalking.SetActive(true);

                dialogueText.text =
                    "Raj: Ohh damnnn, surprise???? Show!";
                break;

            case 6:
                if (bedroomBG != null)
                    bedroomBG.SetActive(true);

                if (rohanHoldingPendrive != null)
                    rohanHoldingPendrive.SetActive(true);

                if (rajNormal != null)
                    rajNormal.SetActive(true);

                dialogueText.text =
                    "Rohan: Look, I have GTA Fan Andreas in it!";
                break;

            case 7:
                if (bedroomBG != null)
                    bedroomBG.SetActive(true);

                if (rohanNormal != null)
                    rohanNormal.SetActive(true);

                if (rajHappy != null)
                    rajHappy.SetActive(true);

                dialogueText.text =
                    "Raj: Whatttt???? Damnnn, thanksss vrooo! Let's install it here!";
                break;

            case 8:
                if (pendriveInserting != null)
                    pendriveInserting.SetActive(true);

                dialogueText.text = "";
                break;

            case 9:
                if (rajRohanHappy != null)
                    rajRohanHappy.SetActive(true);

                dialogueText.text =
                    "Raj: Damnn brooo!!! This game is actually workinggg....\n" +
                    "Can't believe I have GTA Fan Andreas working on my laptop!";
                break;

            case 10:
                if (rajRohanHappy != null)
                    rajRohanHappy.SetActive(true);

                dialogueText.text =
                    "Raj: Ahh yesss damnn brooo, it's so niceee!";
                break;

            case 11:
                if (playEffects)
                {
                    dialogueText.text = "";
                    terrifiedSceneCoroutine =
                        StartCoroutine(FadeToTerrifiedScene());
                }
                else
                {
                    // Show the completed state directly when rewinding.
                    if (rajRohanTerrified != null)
                        rajRohanTerrified.SetActive(true);

                    dialogueText.text =
                        "Aaiilaa!!! What is this!!! What is happening???";
                }
                break;

            case 12:
                if (rajRohanTerrified != null)
                    rajRohanTerrified.SetActive(true);

                dialogueText.text =
                    "Rohan: This didn't happen to meee!";
                break;

            case 13:
                if (rajRohanTerrified != null)
                    rajRohanTerrified.SetActive(true);

                dialogueText.text =
                    "Raj: Ahhh, I think my laptop is infected with a virus!!!";
                break;

            case 14:
                if (rajRohanTerrified != null)
                    rajRohanTerrified.SetActive(true);

                dialogueText.text =
                    "Raj: We need to investigate this virus! Click below to begin.";

                if (startMissionButton != null)
                    startMissionButton.SetActive(true);

                break;

            default:
                dialogueText.text = "";
                break;
        }
    }

    // Called by the Start Mission button.
    public void StartVirusMission()
    {
        if (missionStarted || missionCompleted || isLoadingScene)
            return;

        if (missionLauncher == null)
        {
            Debug.LogError("MissionLauncher is not assigned!");
            return;
        }

        missionStarted = true;

        if (startMissionButton != null)
            startMissionButton.SetActive(false);

        missionLauncher.LaunchVirusMission();
    }

    // Called by MissionLauncher when Python reports success.
    public void MissionCompleted()
    {
        if (isLoadingScene || missionCompleted)
            return;

        missionStarted = false;
        missionCompleted = true;

        if (startMissionButton != null)
            startMissionButton.SetActive(false);

        if (dialogueText != null)
        {
            dialogueText.text =
                "Raj: Virus quarantined successfully! Press E to continue.";
        }

        Debug.Log(
            "Virus mission completed. Back in Scene 2.4. Press E to continue.");
    }

    // Called when E is pressed after mission completion.
    public void LoadNextScene()
    {
        if (isLoadingScene)
            return;

        StartCoroutine(FadeToNextScene());
    }

    private IEnumerator FadeToNextScene()
    {
        isLoadingScene = true;

        if (fadePanel != null)
            fadePanel.SetActive(true);

        if (fadeCanvasGroup != null)
            fadeCanvasGroup.blocksRaycasts = true;

        yield return StartCoroutine(
            Fade(0f, 1f, fadeDuration)
        );

        if (Application.CanStreamedLevelBeLoaded(nextSceneName))
        {
            SceneManager.LoadScene(nextSceneName);
        }
        else
        {
            Debug.LogError(
                "Cannot load scene: " + nextSceneName +
                ". Check the scene name and active Build Profile.");

            isLoadingScene = false;

            if (fadeCanvasGroup != null)
            {
                fadeCanvasGroup.alpha = 0f;
                fadeCanvasGroup.blocksRaycasts = false;
            }
        }
    }

    private IEnumerator FadeToTerrifiedScene()
    {
        yield return StartCoroutine(
            Fade(0f, 1f, fadeDuration)
        );

        if (rajRohanHappy != null)
            rajRohanHappy.SetActive(false);

        if (rajRohanTerrified != null)
            rajRohanTerrified.SetActive(true);

        yield return new WaitForSeconds(0.2f);

        if (dialogueText != null)
        {
            dialogueText.text =
                "Aaiilaa!!! What is this!!! What is happening???";
        }

        yield return StartCoroutine(
            Fade(1f, 0f, fadeDuration)
        );

        terrifiedSceneCoroutine = null;
    }

    private IEnumerator Fade(
        float startAlpha,
        float endAlpha,
        float duration)
    {
        if (fadeCanvasGroup == null)
            yield break;

        float elapsed = 0f;

        fadeCanvasGroup.alpha = startAlpha;

        while (elapsed < duration)
        {
            elapsed += Time.deltaTime;

            fadeCanvasGroup.alpha = Mathf.Lerp(
                startAlpha,
                endAlpha,
                Mathf.Clamp01(elapsed / duration)
            );

            yield return null;
        }

        fadeCanvasGroup.alpha = endAlpha;

        if (endAlpha == 0f)
            fadeCanvasGroup.blocksRaycasts = false;
    }

    private void ResetSceneVisuals()
    {
        if (scene4BG != null)
            scene4BG.SetActive(false);

        if (bedroomBG != null)
            bedroomBG.SetActive(false);

        if (pendriveInserting != null)
            pendriveInserting.SetActive(false);

        if (rajRohanHappy != null)
            rajRohanHappy.SetActive(false);

        if (rajRohanTerrified != null)
            rajRohanTerrified.SetActive(false);

        HideAllCharacters();
    }

    private void HideAllCharacters()
    {
        if (rohanNormal != null)
            rohanNormal.SetActive(false);

        if (rohanTalking != null)
            rohanTalking.SetActive(false);

        if (rohanHoldingPendrive != null)
            rohanHoldingPendrive.SetActive(false);

        if (rajNormal != null)
            rajNormal.SetActive(false);

        if (rajTalking != null)
            rajTalking.SetActive(false);

        if (rajHappy != null)
            rajHappy.SetActive(false);
    }
}