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

    private Coroutine fadeCoroutine;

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

        ResetVisuals();

        if (scene5BG != null)
            scene5BG.SetActive(true);

        SetActive(rohanNormal, true);
        SetActive(rajNormal, true);
        SetActive(simranTalking, true);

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

        // W = previous dialogue
        if (Input.GetKeyDown(KeyCode.W))
        {
            PreviousDialogue();
            return;
        }

        // E = next dialogue
        if (Input.GetKeyDown(KeyCode.E))
        {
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
        if (dialogueText == null || dialogueIndex >= 14)
            return;

        dialogueIndex++;
        DisplayDialogue(dialogueIndex, true);
    }

    void PreviousDialogue()
    {
        if (dialogueIndex <= 0)
            return;

        // Cancel a pending fade if the dialogue is being rewound.
        if (fadeCoroutine != null)
        {
            StopCoroutine(fadeCoroutine);
            fadeCoroutine = null;
        }

        isFading = false;
        finalDialogueReached = false;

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

        ResetVisuals();

        switch (step)
        {
            case 0:
                if (scene5BG != null)
                    scene5BG.SetActive(true);

                SetActive(rohanNormal, true);
                SetActive(rajNormal, true);
                SetActive(simranTalking, true);

                dialogueText.text =
                    "Ahhh!!! This Java Practical is so boring";
                break;

            case 1:
                SetActive(scene5BG, true);

                SetActive(rohanNormal, true);
                SetActive(rajTalking, true);
                SetActive(simranNormal, true);

                dialogueText.text =
                    "Nahhh It aint....Do the practicals honestly and see its very much interesting";
                break;

            case 2:
                SetActive(scene5BG, true);

                SetActive(rohanTalking, true);
                SetActive(rajNormal, true);
                SetActive(simranNormal, true);

                dialogueText.text =
                    "Ahhh yesss I totally agree with it";
                break;

            case 3:
                SetActive(scene5BG, true);

                SetActive(rohanNormal, true);
                SetActive(rajTalking, true);
                SetActive(simranNormal, true);

                dialogueText.text = "Yep Broo";
                break;

            case 4:
                SetActive(scene5BG, true);

                SetActive(rohanNormal, true);
                SetActive(rajNormal, true);
                SetActive(simranTalking, true);

                dialogueText.text =
                    "I only like the GUI practical.. Its kinda interesting";
                break;

            case 5:
                SetActive(scene5BG, true);

                SetActive(rohanTalking, true);
                SetActive(rajNormal, true);
                SetActive(simranNormal, true);

                dialogueText.text =
                    "Ahh but today the computers are pretty slow arent they?";
                break;

            case 6:
                SetActive(scene5BG, true);

                SetActive(rohanNormal, true);
                SetActive(rajNormal, true);
                SetActive(simranTalking, true);

                dialogueText.text =
                    "Yess indeed they are slow and mine computer sends weird requests....I didnt open anything tho";
                break;

            case 7:
                SetActive(onePCDisconnected, true);

                dialogueText.text =
                    "<i>(One PC got disconnected)</i>";
                break;

            case 8:
                SetActive(onePCDisconnected, true);

                SetActive(rohanSurprised, true);
                SetActive(rajNormal, true);
                SetActive(simranNormal, true);

                dialogueText.text =
                    "Ahh you see this mine Pc just disconnected ahh!!";
                break;

            case 9:
                SetActive(allPCDisconnected, true);

                dialogueText.text =
                    "<i>(All the PCs got disconnected)</i>";
                break;

            case 10:
                SetActive(allPCDisconnected, true);

                SetActive(rohanNormal, true);
                SetActive(rajNormal, true);
                SetActive(simranSurprised, true);

                dialogueText.text =
                    "Whaatttt mine too PC disconnected!!";
                break;

            case 11:
                SetActive(allPCDisconnected, true);

                SetActive(rohanNormal, true);
                SetActive(rajSurprised, true);
                SetActive(simranSurprised, true);

                dialogueText.text =
                    "Heinnnn???? This is very unusual ahh!!! What the hell is happening";
                break;

            case 12:
                SetActive(allPCDisconnected, true);

                dialogueText.text =
                    "Something is spreading through the college network...";
                break;

            case 13:
                SetActive(allPCDisconnected, true);

                dialogueText.text =
                    "One by one, all the computers in the lab are shutting down...";
                break;

            case 14:
                SetActive(allPCDisconnected, true);

                if (playEffects)
                {
                    dialogueText.text = "";
                    fadeCoroutine = StartCoroutine(FadeOutAtEnd());
                }
                else
                {
                    // Restore the final black-screen state when rewinding.
                    dialogueText.text = "";

                    if (fadeCanvasGroup != null)
                    {
                        fadeCanvasGroup.alpha = 1f;
                        fadeCanvasGroup.blocksRaycasts = true;
                    }

                    finalDialogueReached = true;
                }
                break;

            default:
                dialogueText.text = "";
                break;
        }
    }

    private void ResetVisuals()
    {
        SetActive(scene5BG, false);
        SetActive(onePCDisconnected, false);
        SetActive(allPCDisconnected, false);

        HideAllCharacters();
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

        if (fadeCanvasGroup != null)
        {
            fadeCanvasGroup.alpha = 1f;
            fadeCanvasGroup.blocksRaycasts = true;
        }

        finalDialogueReached = true;
        isFading = false;
        fadeCoroutine = null;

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

    IEnumerator Fade(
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
    }
}