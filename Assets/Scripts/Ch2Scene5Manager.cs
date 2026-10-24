
using System.Collections;
using TMPro;
using UnityEngine;
using UnityEngine.SceneManagement;

public class Ch2Scene5Manager : MonoBehaviour
{
    [Header("Dialogue UI")]
    public TMP_Text dialogueText;
    public GameObject fadePanel;

    [Header("Backgrounds")]
    public GameObject scene5BG;
    public GameObject onePCDisconnected;
    public GameObject allPCDisconnected;

    [Header("Rohan Sprites")]
    public GameObject rohanNormal;
    public GameObject rohanTalking;
    public GameObject rohanSurprised;

    [Header("Raj Sprites")]
    public GameObject rajNormal;
    public GameObject rajTalking;
    public GameObject rajSurprised;

    [Header("Simran Sprites")]
    public GameObject simranNormal;
    public GameObject simranTalking;
    public GameObject simranSurprised;

    [Header("Scene Transition")]
    public string nextSceneName = "Ch2_scene6";
    public float fadeDuration = 1.5f;

    private int dialogueIndex = 0;
    private CanvasGroup fadeCanvasGroup;
    private bool isFading = false;
    private bool isLoadingScene = false;
    private bool finalDialogueReached = false;

    void Start()
    {
        // Fade panel setup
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

        // Background setup
        if (scene5BG != null) scene5BG.SetActive(true);
        if (onePCDisconnected != null) onePCDisconnected.SetActive(false);
        if (allPCDisconnected != null) allPCDisconnected.SetActive(false);

        // Character setup
        SetActive(rohanNormal, true);
        SetActive(rohanTalking, false);
        SetActive(rohanSurprised, false);

        SetActive(rajNormal, true);
        SetActive(rajTalking, false);
        SetActive(rajSurprised, false);

        SetActive(simranNormal, false);
        SetActive(simranTalking, true);
        SetActive(simranSurprised, false);

        if (dialogueText != null)
        {
            dialogueText.text =
                "Ahhh!!! This Java Practical is so boring";
        }
        else
        {
            Debug.LogError("Dialogue Text is not assigned!");
        }
    }

    void Update()
    {
        if (isFading || isLoadingScene)
            return;

        if (Input.GetKeyDown(KeyCode.E))
        {
            // After the final fade, E loads Scene 6.
            if (finalDialogueReached)
            {
                StartCoroutine(LoadNextScene());
                return;
            }

            NextDialogue();
        }
    }

    void NextDialogue()
    {
        if (dialogueText == null)
            return;

        dialogueIndex++;

        switch (dialogueIndex)
        {
            case 1:
                SetActive(simranTalking, false);
                SetActive(simranNormal, true);

                SetActive(rajNormal, false);
                SetActive(rajTalking, true);

                SetActive(rohanNormal, true);
                SetActive(rohanTalking, false);

                dialogueText.text =
                    "Nahhh It aint....Do the practicals honestly and see its very much interesting";
                break;

            case 2:
                SetActive(rajTalking, false);
                SetActive(rajNormal, true);

                SetActive(rohanNormal, false);
                SetActive(rohanTalking, true);

                SetActive(simranNormal, true);
                SetActive(simranTalking, false);

                dialogueText.text =
                    "Ahhh yesss I totally agree with it";
                break;

            case 3:
                SetActive(rohanTalking, false);
                SetActive(rohanNormal, true);

                SetActive(rajNormal, false);
                SetActive(rajTalking, true);

                dialogueText.text = "Yep Broo";
                break;

            case 4:
                SetActive(rajTalking, false);
                SetActive(rajNormal, true);

                SetActive(simranNormal, false);
                SetActive(simranTalking, true);

                dialogueText.text =
                    "I only like the GUI practical.. Its kinda interesting";
                break;

            case 5:
                SetActive(simranTalking, false);
                SetActive(simranNormal, true);

                SetActive(rohanNormal, false);
                SetActive(rohanTalking, true);

                dialogueText.text =
                    "Ahh but today the computers are pretty slow arent they?";
                break;

            case 6:
                SetActive(rohanTalking, false);
                SetActive(rohanNormal, true);

                SetActive(simranNormal, false);
                SetActive(simranTalking, true);

                dialogueText.text =
                    "Yess indeed they are slow and mine computer sends weird requests....I didnt open anything tho";
                break;

            case 7:
                HideAllCharacters();

                SetActive(scene5BG, false);
                SetActive(onePCDisconnected, true);
                SetActive(allPCDisconnected, false);

                dialogueText.text =
                    "<i>(One PC got disconnected)</i>";
                break;

            case 8:
                SetActive(onePCDisconnected, true);

                SetActive(rohanNormal, false);
                SetActive(rohanTalking, false);
                SetActive(rohanSurprised, true);

                SetActive(rajNormal, true);
                SetActive(rajTalking, false);
                SetActive(rajSurprised, false);

                SetActive(simranNormal, true);
                SetActive(simranTalking, false);
                SetActive(simranSurprised, false);

                dialogueText.text =
                    "Ahh you see this mine Pc just disconnected ahh!!";
                break;

            case 9:
                HideAllCharacters();

                SetActive(onePCDisconnected, false);
                SetActive(allPCDisconnected, true);
                SetActive(scene5BG, false);

                dialogueText.text =
                    "<i>(All the PCs got disconnected)</i>";
                break;

            case 10:
                SetActive(allPCDisconnected, true);

                SetActive(rohanSurprised, false);
                SetActive(rohanNormal, true);
                SetActive(rohanTalking, false);

                SetActive(rajNormal, true);
                SetActive(rajTalking, false);
                SetActive(rajSurprised, false);

                SetActive(simranNormal, false);
                SetActive(simranTalking, false);
                SetActive(simranSurprised, true);

                dialogueText.text =
                    "Whaatttt mine too PC disconnected!!";
                break;

            case 11:
                SetActive(simranSurprised, true);
                SetActive(simranNormal, false);
                SetActive(simranTalking, false);

                SetActive(rajNormal, false);
                SetActive(rajTalking, false);
                SetActive(rajSurprised, true);

                SetActive(rohanNormal, true);
                SetActive(rohanTalking, false);
                SetActive(rohanSurprised, false);

                dialogueText.text =
                    "Heinnnn???? This is very unusual ahh!!! What the hell is happening";
                break;

            case 12:
                dialogueText.text =
                    "Something is spreading through the college network...";
                break;

            case 13:
                dialogueText.text =
                    "One by one, all the computers in the lab are shutting down...";
                break;

            case 14:
                StartCoroutine(FadeOutAtEnd());
                break;

            default:
                Debug.Log("End of Scene 5 dialogue.");
                break;
        }
    }

    private void SetActive(GameObject obj, bool active)
    {
        if (obj != null)
            obj.SetActive(active);
    }

    void HideAllCharacters()
    {
        SetActive(rohanNormal, false);
        SetActive(rohanTalking, false);
        SetActive(rohanSurprised, false);

        SetActive(rajNormal, false);
        SetActive(rajTalking, false);
        SetActive(rajSurprised, false);

        SetActive(simranNormal, false);
        SetActive(simranTalking, false);
        SetActive(simranSurprised, false);
    }

    IEnumerator FadeOutAtEnd()
    {
        isFading = true;

        if (dialogueText != null)
            dialogueText.text = "";

        yield return StartCoroutine(
            Fade(0f, 1f, fadeDuration)
        );

        // Keep the screen black and wait for E.
        if (fadeCanvasGroup != null)
        {
            fadeCanvasGroup.alpha = 1f;
            fadeCanvasGroup.blocksRaycasts = true;
        }

        finalDialogueReached = true;
        isFading = false;

        Debug.Log("Scene 5 finished. Press E to load Scene 6.");
    }

    IEnumerator LoadNextScene()
    {
        if (isLoadingScene)
            yield break;

        isLoadingScene = true;

        if (fadePanel != null)
            fadePanel.SetActive(true);

        if (fadeCanvasGroup != null)
        {
            fadeCanvasGroup.alpha = 1f;
            fadeCanvasGroup.blocksRaycasts = true;
        }

        if (Application.CanStreamedLevelBeLoaded(nextSceneName))
        {
            SceneManager.LoadScene(nextSceneName);
        }
        else
        {
            Debug.LogError(
                "Cannot load scene: " + nextSceneName +
                ". Add Ch2_scene6 to the active Build Profile.");

            isLoadingScene = false;
            finalDialogueReached = false;

            if (fadeCanvasGroup != null)
            {
                fadeCanvasGroup.alpha = 0f;
                fadeCanvasGroup.blocksRaycasts = false;
            }
        }

        yield return null;
    }

    IEnumerator Fade(float startAlpha, float endAlpha, float duration)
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
    }
}
