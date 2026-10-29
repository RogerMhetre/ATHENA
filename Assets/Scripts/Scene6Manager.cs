using UnityEngine;
using TMPro;
using System.Collections;
using UnityEngine.SceneManagement;

public class Scene6Manager : MonoBehaviour
{
    [Header("Dialogue UI")]
    public GameObject dialogueBox;
    public TMP_Text dialogueText;
    public MissionLauncher missionLauncher;
    public GameObject startMissionButton;

    [Header("Backgrounds")]
    public GameObject collegeLab;
    public GameObject athenaTeaching;
    public GameObject athenaTeaching1;
    public GameObject athenaTeaching2;
    public GameObject athenaTeaching3;

    [Header("Raj")]
    public GameObject rajStanding;
    public GameObject rajTalking;

    [Header("Rohan")]
    public GameObject rohanStanding;
    public GameObject rohanTalking;
    public GameObject rohanShocked;

    [Header("Simran")]
    public GameObject simranStanding;
    public GameObject simranTalking;
    public GameObject simranShocked;

    [Header("Athena")]
    public GameObject athenaNormal;
    public GameObject athenaTalking;

    [Header("Fade")]
    public GameObject fadePanel;
    public float fadeDuration = 1f;

    [Header("Scene Transition")]
    public string nextSceneName = "Scene3.1";

    private int dialogueIndex = 0;
    private bool dialogueFinished = false;
    private bool teachingStarted = false;
    private bool missionStarted = false;
    private bool sceneEnding = false;
    private bool loadingNextScene = false;

    // 0 = Teaching
    // 1 = Teaching1
    // 2 = Teaching2
    // 3 = Teaching3
    private int teachingIndex = 0;

    private Coroutine sceneEndingCoroutine;

    private string[] dialogues =
    {
        "Raj: Ahh!! We dont know what is happening!!!!!!!!!",
        "Athena: Hello studentsssz!!!",
        "Raj: Hello Athenaa Pleased to see you",
        "Rohan & Simran: A-A-A-Atheenaaaa",
        "Raj: Yess!!!!! This is Athenaaa you guys wanted to meet her right???",
        "Athena: Hello Rohan and Simran",
        "Simran: Hiii!! Athena waitttt how do you know our names?",
        "Athena: I know everythinggg and I also know that you guys are in some trouble Am I right?",
        "Rohan: Yess yess something is happening wid our lab",
        "Raj: Yess Athena!!! All our computers are shutting down slowly and we dont know what is happening",
        "Athena: Its the worms that is affecting your machines",
        "Simran: Worms!!! Ewww I hate worms how can they affect the system!!",
        "Athena: Nahhh!! These are computer worms let me explain"
    };

    private void Start()
    {
        if (fadePanel != null)
        {
            CanvasGroup fadeGroup = fadePanel.GetComponent<CanvasGroup>();

            if (fadeGroup == null)
                fadeGroup = fadePanel.AddComponent<CanvasGroup>();

            fadeGroup.alpha = 0f;
            fadeGroup.blocksRaycasts = false;
            fadePanel.SetActive(true);
        }
        else
        {
            Debug.LogError("Fade Panel is not assigned!");
        }

        if (startMissionButton != null)
            startMissionButton.SetActive(false);

        SetActive(collegeLab, true);
        SetActive(athenaTeaching, false);
        SetActive(athenaTeaching1, false);
        SetActive(athenaTeaching2, false);
        SetActive(athenaTeaching3, false);

        SetRajStanding();
        SetRohanStanding();
        SetSimranStanding();

        SetActive(athenaNormal, false);
        SetActive(athenaTalking, false);

        SetActive(dialogueBox, true);

        dialogueIndex = 0;
        dialogueFinished = false;
        teachingStarted = false;
        teachingIndex = 0;
        missionStarted = false;
        sceneEnding = false;
        loadingNextScene = false;

        ShowDialogue();
        UpdateCharacters();
    }

    private void Update()
    {
        if (sceneEnding || missionStarted || loadingNextScene)
            return;

        if (startMissionButton != null && startMissionButton.activeSelf)
            return;

        // W = previous dialogue or teaching slide.
        if (Input.GetKeyDown(KeyCode.W))
        {
            if (teachingStarted)
            {
                PreviousTeachingSlide();
            }
            else if (!dialogueFinished)
            {
                PreviousDialogue();
            }

            return;
        }

        // E = next dialogue or teaching slide.
        if (Input.GetKeyDown(KeyCode.E))
        {
            if (!dialogueFinished)
            {
                NextDialogue();
            }
            else if (!teachingStarted)
            {
                StartCoroutine(StartTeaching());
            }
            else
            {
                NextTeachingSlide();
            }
        }
    }

    // =========================================================
    // DIALOGUE
    // =========================================================

    private void ShowDialogue()
    {
        if (dialogueText == null)
            return;

        if (dialogueIndex >= 0 && dialogueIndex < dialogues.Length)
            dialogueText.text = dialogues[dialogueIndex];
    }

    private void NextDialogue()
    {
        if (dialogueIndex < dialogues.Length - 1)
        {
            dialogueIndex++;
            UpdateCharacters();
            ShowDialogue();
        }
        else
        {
            dialogueFinished = true;

            if (dialogueText != null)
                dialogueText.text = "";

            SetActive(dialogueBox, false);
        }
    }

    private void PreviousDialogue()
    {
        if (dialogueIndex <= 0)
            return;

        dialogueIndex--;

        dialogueFinished = false;

        SetActive(dialogueBox, true);

        UpdateCharacters();
        ShowDialogue();
    }

    // =========================================================
    // CHARACTER CHANGES
    // =========================================================

    private void UpdateCharacters()
    {
        SetRajStanding();
        SetRohanStanding();
        SetSimranStanding();

        SetActive(athenaNormal, false);
        SetActive(athenaTalking, false);

        switch (dialogueIndex)
        {
            case 0:
                SetRajTalking();
                break;

            case 1:
                SetActive(athenaTalking, true);
                SetRohanShocked();
                SetSimranShocked();
                break;

            case 2:
                SetActive(athenaNormal, true);
                SetRajTalking();
                break;

            case 3:
                SetActive(athenaNormal, true);
                SetRohanShocked();
                SetSimranShocked();
                break;

            case 4:
                SetActive(athenaNormal, true);
                SetRajTalking();
                break;

            case 5:
                SetActive(athenaTalking, true);
                break;

            case 6:
                SetActive(athenaNormal, true);
                SetSimranTalking();
                break;

            case 7:
                SetActive(athenaTalking, true);
                break;

            case 8:
                SetActive(athenaNormal, true);
                SetRohanTalking();
                break;

            case 9:
                SetActive(athenaNormal, true);
                SetRajTalking();
                break;

            case 10:
                SetActive(athenaTalking, true);
                break;

            case 11:
                SetActive(athenaNormal, true);
                SetSimranTalking();
                break;

            case 12:
                SetActive(athenaTalking, true);
                break;
        }
    }

    // =========================================================
    // RAJ
    // =========================================================

    private void SetRajStanding()
    {
        SetActive(rajStanding, true);
        SetActive(rajTalking, false);
    }

    private void SetRajTalking()
    {
        SetActive(rajStanding, false);
        SetActive(rajTalking, true);
    }

    // =========================================================
    // ROHAN
    // =========================================================

    private void SetRohanStanding()
    {
        SetActive(rohanStanding, true);
        SetActive(rohanTalking, false);
        SetActive(rohanShocked, false);
    }

    private void SetRohanTalking()
    {
        SetActive(rohanStanding, false);
        SetActive(rohanTalking, true);
        SetActive(rohanShocked, false);
    }

    private void SetRohanShocked()
    {
        SetActive(rohanStanding, false);
        SetActive(rohanTalking, false);
        SetActive(rohanShocked, true);
    }

    // =========================================================
    // SIMRAN
    // =========================================================

    private void SetSimranStanding()
    {
        SetActive(simranStanding, true);
        SetActive(simranTalking, false);
        SetActive(simranShocked, false);
    }

    private void SetSimranTalking()
    {
        SetActive(simranStanding, false);
        SetActive(simranTalking, true);
        SetActive(simranShocked, false);
    }

    private void SetSimranShocked()
    {
        SetActive(simranStanding, false);
        SetActive(simranTalking, false);
        SetActive(simranShocked, true);
    }

    // =========================================================
    // START TEACHING
    // =========================================================

    private IEnumerator StartTeaching()
    {
        if (teachingStarted || sceneEnding || missionStarted)
            yield break;

        teachingStarted = true;
        teachingIndex = 0;

        yield return StartCoroutine(Fade(1f));

        SetActive(collegeLab, false);

        SetActive(rajStanding, false);
        SetActive(rajTalking, false);

        SetActive(rohanStanding, false);
        SetActive(rohanTalking, false);
        SetActive(rohanShocked, false);

        SetActive(simranStanding, false);
        SetActive(simranTalking, false);
        SetActive(simranShocked, false);

        SetActive(athenaNormal, false);
        SetActive(athenaTalking, false);

        SetActive(athenaTeaching, true);
        SetActive(athenaTeaching1, false);
        SetActive(athenaTeaching2, false);
        SetActive(athenaTeaching3, false);

        SetActive(dialogueBox, false);

        yield return StartCoroutine(Fade(0f));
    }

    // =========================================================
    // TEACHING SLIDES
    // =========================================================

    private void NextTeachingSlide()
    {
        if (!teachingStarted || sceneEnding)
            return;

        if (teachingIndex < 3)
        {
            teachingIndex++;
            ShowTeachingSlide();
        }
        else
        {
            sceneEnding = true;
            sceneEndingCoroutine = StartCoroutine(EndScene());
        }
    }

    private void PreviousTeachingSlide()
    {
        if (!teachingStarted || teachingIndex <= 0)
            return;

        teachingIndex--;
        ShowTeachingSlide();
    }

    private void ShowTeachingSlide()
    {
        SetActive(athenaTeaching, teachingIndex == 0);
        SetActive(athenaTeaching1, teachingIndex == 1);
        SetActive(athenaTeaching2, teachingIndex == 2);
        SetActive(athenaTeaching3, teachingIndex == 3);
    }

    // =========================================================
    // END SCENE
    // =========================================================

    private IEnumerator EndScene()
    {
        yield return StartCoroutine(Fade(1f));

        SetActive(dialogueBox, true);

        if (dialogueText != null)
        {
            dialogueText.text =
                "You have learned about computer worms! Click below to begin the mission.";
        }

        if (startMissionButton != null)
            startMissionButton.SetActive(true);

        yield return StartCoroutine(Fade(0f));

        sceneEnding = false;
        sceneEndingCoroutine = null;
    }

    // =========================================================
    // START WORM MISSION
    // =========================================================

    public void StartWormMission()
    {
        if (missionStarted || loadingNextScene)
            return;

        if (missionLauncher == null)
        {
            Debug.LogError(
                "MissionLauncher is not assigned in the Inspector!");
            return;
        }

        missionStarted = true;

        if (startMissionButton != null)
            startMissionButton.SetActive(false);

        missionLauncher.LaunchWormMission();
    }

    // =========================================================
    // LOAD NEXT SCENE
    // =========================================================

    public void LoadNextScene()
    {
        if (loadingNextScene)
            return;

        loadingNextScene = true;
        StartCoroutine(FadeAndLoadNextScene());
    }

    private IEnumerator FadeAndLoadNextScene()
    {
        if (fadePanel != null)
        {
            fadePanel.SetActive(true);
            yield return StartCoroutine(Fade(1f));
        }

        if (!Application.CanStreamedLevelBeLoaded(nextSceneName))
        {
            Debug.LogError(
                "Cannot load scene '" + nextSceneName +
                "'. Check the exact scene name and add it to Build Profiles.");

            loadingNextScene = false;

            if (fadePanel != null)
                yield return StartCoroutine(Fade(0f));

            yield break;
        }

        SceneManager.LoadScene(nextSceneName);
    }

    // =========================================================
    // FADE
    // =========================================================

    private IEnumerator Fade(float targetAlpha)
    {
        if (fadePanel == null)
            yield break;

        CanvasGroup canvasGroup = fadePanel.GetComponent<CanvasGroup>();

        if (canvasGroup == null)
            canvasGroup = fadePanel.AddComponent<CanvasGroup>();

        float startAlpha = canvasGroup.alpha;
        float time = 0f;

        canvasGroup.blocksRaycasts = targetAlpha > 0f;

        while (time < fadeDuration)
        {
            time += Time.deltaTime;

            canvasGroup.alpha = Mathf.Lerp(
                startAlpha,
                targetAlpha,
                Mathf.Clamp01(time / fadeDuration)
            );

            yield return null;
        }

        canvasGroup.alpha = targetAlpha;
        canvasGroup.blocksRaycasts = targetAlpha > 0f;
    }

    // =========================================================
    // UTILITY
    // =========================================================

    private void SetActive(GameObject obj, bool active)
    {
        if (obj != null)
            obj.SetActive(active);
    }
}