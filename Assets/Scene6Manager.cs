using UnityEngine;
using TMPro;
using System.Collections;
using System.Collections.Generic;

public class Scene6Manager : MonoBehaviour
{
    [Header("Dialogue UI")]
    public GameObject dialogueBox;
    public TMP_Text dialogueText;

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

    private int dialogueIndex = 0;

    private bool dialogueFinished = false;
    private bool teachingStarted = false;

    // 0 = Teaching
    // 1 = Teaching1
    // 2 = Teaching2
    // 3 = Teaching3
    private int teachingIndex = 0;

    private bool isTransitioning = false;

    private class SceneSnapshot
    {
        public int dialogueIndex;
        public int teachingIndex;
        public bool dialogueFinished;
        public bool teachingStarted;
        public string dialogueText;
        public bool dialogueBoxActive;
        public float fadeAlpha;
        public bool[] activeStates;
    }

    private Stack<SceneSnapshot> history = new Stack<SceneSnapshot>();
    private GameObject[] sceneObjects;


    // =========================================================
    // DIALOGUES
    // =========================================================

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


    // =========================================================
    // START
    // =========================================================

    private void Start()
    {
        // Make FadePanel invisible at the beginning
        CanvasGroup fadeGroup = fadePanel.GetComponent<CanvasGroup>();

        if (fadeGroup == null)
        {
            fadeGroup = fadePanel.AddComponent<CanvasGroup>();
        }

        fadeGroup.alpha = 0f;


        // -----------------------------------------------------
        // BACKGROUNDS
        // -----------------------------------------------------

        collegeLab.SetActive(true);

        athenaTeaching.SetActive(false);
        athenaTeaching1.SetActive(false);
        athenaTeaching2.SetActive(false);
        athenaTeaching3.SetActive(false);


        // -----------------------------------------------------
        // CHARACTERS
        // -----------------------------------------------------

        SetRajStanding();
        SetRohanStanding();
        SetSimranStanding();

        athenaNormal.SetActive(false);
        athenaTalking.SetActive(false);


        // -----------------------------------------------------
        // DIALOGUE
        // -----------------------------------------------------

        dialogueBox.SetActive(true);

        dialogueIndex = 0;
        dialogueFinished = false;
        teachingStarted = false;

        teachingIndex = 0;
        isTransitioning = false;
        history.Clear();

        sceneObjects = new GameObject[]
        {
            dialogueBox,
            collegeLab,
            athenaTeaching,
            athenaTeaching1,
            athenaTeaching2,
            athenaTeaching3,
            rajStanding,
            rajTalking,
            rohanStanding,
            rohanTalking,
            rohanShocked,
            simranStanding,
            simranTalking,
            simranShocked,
            athenaNormal,
            athenaTalking
        };

        ShowDialogue();
    }


    // =========================================================
    // UPDATE
    // =========================================================

    private void Update()
    {
        if (isTransitioning)
            return;

        if (Input.GetKeyDown(KeyCode.E))
        {
            SaveSnapshot();

            // FIRST HALF - CHARACTER DIALOGUE
            if (!dialogueFinished)
            {
                NextDialogue();
            }
            // SECOND HALF - TEACHING BACKGROUNDS
            else if (!teachingStarted)
            {
                StartCoroutine(StartTeaching());
            }
            // TEACHING SLIDES
            else
            {
                NextTeachingSlide();
            }
        }

        if (Input.GetKeyDown(KeyCode.Q))
        {
            PreviousStep();
        }
    }

    private void SaveSnapshot()
    {
        CanvasGroup fadeGroup = fadePanel.GetComponent<CanvasGroup>();

        SceneSnapshot snapshot = new SceneSnapshot();
        snapshot.dialogueIndex = dialogueIndex;
        snapshot.teachingIndex = teachingIndex;
        snapshot.dialogueFinished = dialogueFinished;
        snapshot.teachingStarted = teachingStarted;
        snapshot.dialogueText = dialogueText.text;
        snapshot.dialogueBoxActive = dialogueBox.activeSelf;
        snapshot.fadeAlpha = fadeGroup != null ? fadeGroup.alpha : 0f;
        snapshot.activeStates = new bool[sceneObjects.Length];

        for (int i = 0; i < sceneObjects.Length; i++)
        {
            snapshot.activeStates[i] = sceneObjects[i] != null && sceneObjects[i].activeSelf;
        }

        history.Push(snapshot);
    }

    private void PreviousStep()
    {
        if (history.Count == 0)
            return;

        StopAllCoroutines();
        isTransitioning = false;

        SceneSnapshot snapshot = history.Pop();

        dialogueIndex = snapshot.dialogueIndex;
        teachingIndex = snapshot.teachingIndex;
        dialogueFinished = snapshot.dialogueFinished;
        teachingStarted = snapshot.teachingStarted;
        dialogueText.text = snapshot.dialogueText;
        dialogueBox.SetActive(snapshot.dialogueBoxActive);

        for (int i = 0; i < sceneObjects.Length; i++)
        {
            if (sceneObjects[i] != null)
                sceneObjects[i].SetActive(snapshot.activeStates[i]);
        }

        CanvasGroup fadeGroup = fadePanel.GetComponent<CanvasGroup>();
        if (fadeGroup == null)
            fadeGroup = fadePanel.AddComponent<CanvasGroup>();

        fadeGroup.alpha = snapshot.fadeAlpha;
    }

    // =========================================================
    // SHOW DIALOGUE
    // =========================================================

    private void ShowDialogue()
    {
        if (dialogueIndex < dialogues.Length)
        {
            dialogueText.text = dialogues[dialogueIndex];
        }
    }


    // =========================================================
    // NEXT DIALOGUE
    // =========================================================

    private void NextDialogue()
    {
        dialogueIndex++;

        if (dialogueIndex >= dialogues.Length)
        {
            dialogueFinished = true;

            dialogueText.text = "";

            dialogueBox.SetActive(false);

            return;
        }

        UpdateCharacters();

        ShowDialogue();
    }


    // =========================================================
    // CHARACTER CHANGES
    // =========================================================

    private void UpdateCharacters()
    {
        // Reset everyone
        SetRajStanding();
        SetRohanStanding();
        SetSimranStanding();

        athenaNormal.SetActive(false);
        athenaTalking.SetActive(false);


        switch (dialogueIndex)
        {
            // -------------------------------------------------
            // ATHENA APPEARS
            // -------------------------------------------------

            case 1:

                athenaTalking.SetActive(true);

                SetRohanShocked();
                SetSimranShocked();

                break;


            // -------------------------------------------------
            // RAJ
            // -------------------------------------------------

            case 2:

                athenaNormal.SetActive(true);

                SetRajTalking();

                break;


            // -------------------------------------------------
            // ROHAN + SIMRAN REACT
            // -------------------------------------------------

            case 3:

                athenaNormal.SetActive(true);

                SetRohanShocked();
                SetSimranShocked();

                break;


            // -------------------------------------------------
            // RAJ
            // -------------------------------------------------

            case 4:

                athenaNormal.SetActive(true);

                SetRajTalking();

                break;


            // -------------------------------------------------
            // ATHENA
            // -------------------------------------------------

            case 5:

                athenaTalking.SetActive(true);

                break;


            // -------------------------------------------------
            // SIMRAN
            // -------------------------------------------------

            case 6:

                athenaNormal.SetActive(true);

                SetSimranTalking();

                break;


            // -------------------------------------------------
            // ATHENA
            // -------------------------------------------------

            case 7:

                athenaTalking.SetActive(true);

                break;


            // -------------------------------------------------
            // ROHAN
            // -------------------------------------------------

            case 8:

                athenaNormal.SetActive(true);

                SetRohanTalking();

                break;


            // -------------------------------------------------
            // RAJ
            // -------------------------------------------------

            case 9:

                athenaNormal.SetActive(true);

                SetRajTalking();

                break;


            // -------------------------------------------------
            // ATHENA - WORMS
            // -------------------------------------------------

            case 10:

                athenaTalking.SetActive(true);

                break;


            // -------------------------------------------------
            // SIMRAN - WORMS REACTION
            // -------------------------------------------------

            case 11:

                athenaNormal.SetActive(true);

                SetSimranTalking();

                break;


            // -------------------------------------------------
            // ATHENA - LET ME EXPLAIN
            // -------------------------------------------------

            case 12:

                athenaTalking.SetActive(true);

                break;
        }
    }


    // =========================================================
    // RAJ
    // =========================================================

    private void SetRajStanding()
    {
        rajStanding.SetActive(true);
        rajTalking.SetActive(false);
    }


    private void SetRajTalking()
    {
        rajStanding.SetActive(false);
        rajTalking.SetActive(true);
    }


    // =========================================================
    // ROHAN
    // =========================================================

    private void SetRohanStanding()
    {
        rohanStanding.SetActive(true);
        rohanTalking.SetActive(false);
        rohanShocked.SetActive(false);
    }


    private void SetRohanTalking()
    {
        rohanStanding.SetActive(false);
        rohanTalking.SetActive(true);
        rohanShocked.SetActive(false);
    }


    private void SetRohanShocked()
    {
        rohanStanding.SetActive(false);
        rohanTalking.SetActive(false);
        rohanShocked.SetActive(true);
    }


    // =========================================================
    // SIMRAN
    // =========================================================

    private void SetSimranStanding()
    {
        simranStanding.SetActive(true);
        simranTalking.SetActive(false);
        simranShocked.SetActive(false);
    }


    private void SetSimranTalking()
    {
        simranStanding.SetActive(false);
        simranTalking.SetActive(true);
        simranShocked.SetActive(false);
    }


    private void SetSimranShocked()
    {
        simranStanding.SetActive(false);
        simranTalking.SetActive(false);
        simranShocked.SetActive(true);
    }


    // =========================================================
    // START TEACHING
    // =========================================================

    private IEnumerator StartTeaching()
    {
        isTransitioning = true;
        teachingStarted = true;

        teachingIndex = 0;


        // -----------------------------------------------------
        // FADE TO BLACK
        // -----------------------------------------------------

        yield return StartCoroutine(Fade(1f));


        // -----------------------------------------------------
        // HIDE COLLEGE LAB
        // -----------------------------------------------------

        collegeLab.SetActive(false);


        // -----------------------------------------------------
        // HIDE ALL CHARACTERS
        // -----------------------------------------------------

        rajStanding.SetActive(false);
        rajTalking.SetActive(false);

        rohanStanding.SetActive(false);
        rohanTalking.SetActive(false);
        rohanShocked.SetActive(false);

        simranStanding.SetActive(false);
        simranTalking.SetActive(false);
        simranShocked.SetActive(false);

        athenaNormal.SetActive(false);
        athenaTalking.SetActive(false);


        // -----------------------------------------------------
        // SHOW FIRST TEACHING BACKGROUND
        // -----------------------------------------------------

        athenaTeaching.SetActive(true);

        athenaTeaching1.SetActive(false);
        athenaTeaching2.SetActive(false);
        athenaTeaching3.SetActive(false);


        // -----------------------------------------------------
        // FADE BACK IN
        // -----------------------------------------------------

        yield return StartCoroutine(Fade(0f));
        isTransitioning = false;
    }


    // =========================================================
    // NEXT TEACHING SLIDE
    // =========================================================

    private void NextTeachingSlide()
    {
        teachingIndex++;

        switch (teachingIndex)
        {
            // -------------------------------------------------
            // TEACHING 1
            // -------------------------------------------------

            case 1:

                athenaTeaching.SetActive(false);
                athenaTeaching1.SetActive(true);

                break;


            // -------------------------------------------------
            // TEACHING 2
            // -------------------------------------------------

            case 2:

                athenaTeaching1.SetActive(false);
                athenaTeaching2.SetActive(true);

                break;


            // -------------------------------------------------
            // TEACHING 3
            // -------------------------------------------------

            case 3:

                athenaTeaching2.SetActive(false);
                athenaTeaching3.SetActive(true);

                break;


            // -------------------------------------------------
            // END
            // -------------------------------------------------

            case 4:

                StartCoroutine(EndScene());

                break;
        }
    }


    // =========================================================
    // END SCENE
    // =========================================================

    private IEnumerator EndScene()
    {
        isTransitioning = true;
        // Fade to black after final teaching slide
        yield return StartCoroutine(Fade(1f));

        // Keep final screen black, but allow Q to return to the previous step.
        isTransitioning = false;
    }


    // =========================================================
    // FADE
    // =========================================================

    private IEnumerator Fade(float targetAlpha)
    {
        CanvasGroup canvasGroup = fadePanel.GetComponent<CanvasGroup>();

        if (canvasGroup == null)
        {
            canvasGroup = fadePanel.AddComponent<CanvasGroup>();
        }


        float startAlpha = canvasGroup.alpha;

        float time = 0f;


        while (time < fadeDuration)
        {
            time += Time.deltaTime;

            canvasGroup.alpha = Mathf.Lerp(
                startAlpha,
                targetAlpha,
                time / fadeDuration
            );

            yield return null;
        }


        canvasGroup.alpha = targetAlpha;
    }
}