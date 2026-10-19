using System.Collections;
using System.Collections.Generic;
using TMPro;
using UnityEngine;
using UnityEngine.UI;

public class ClassroomDialogue : MonoBehaviour
{
    // =========================
    // FRIEND 2
    // =========================
    public GameObject frd2Standing;
    public GameObject frd2Talking;

    // =========================
    // FRIEND 1
    // =========================
    public GameObject frd1Arriving;
    public GameObject frd1Standing;
    public GameObject frd1Talking;

    // =========================
    // ROHAN
    // =========================
    public GameObject mainStanding;
    public GameObject mainTalking;

    // =========================
    // TEACHER
    // =========================
    public GameObject teacherArriving;
    public GameObject teacherStanding;
    public GameObject teacherTalking;

    // =========================
    // TEACHER BOARDS
    // =========================
    public GameObject greenboard;
    public GameObject greenboardMalware;
    public GameObject greenboardExample;
    public GameObject greenboardVirus;
    public GameObject greenboardSafety;

    // =========================
    // CORRIDOR BACKGROUND
    // =========================
    public GameObject corridor;

    // =========================
    // DIALOGUE TEXT
    // =========================
    public TextMeshProUGUI dialogueText;

    // =========================
    // FADE PANEL
    // =========================
    public GameObject fadePanel;

    // =========================
    // STUDENT DIALOGUE CONTROL
    // =========================
    private int dialogueIndex = 0;
    private bool friend1Arrived = false;

    // =========================
    // TEACHER CONTROL
    // =========================
    private bool teacherArrived = false;
    private bool teacherLessonStarted = false;
    private int teacherIndex = 0;

    // =========================
    // POST LESSON CONTROL
    // =========================
    private bool postLessonStarted = false;

    // =========================
    // NAVIGATION CONTROL
    // =========================
    private bool isTransitioning = false;

    private Stack<SceneSnapshot> history =
        new Stack<SceneSnapshot>();

    private GameObject classroomBackground;

    // =========================
    // SCENE SNAPSHOT
    // =========================
    private class SceneSnapshot
    {
        public int dialogueIndex;
        public bool friend1Arrived;

        public bool teacherArrived;
        public bool teacherLessonStarted;
        public int teacherIndex;

        public bool postLessonStarted;

        public string dialogueText;

        public GameObject[] objects;
        public bool[] activeStates;

        public float fadeAlpha;
    }

    // =========================
    // STUDENT DIALOGUES
    // =========================
    private string[] dialogues =
    {
        "Hey Rohan!! Good Morning, how are you doing? I heard that your project files got leaked?",

        "Hello Friend 2!! Morning!! Ahhh... Yesterday was a tough day mann... Those files got leaked but something interesting also happened yesterday ykk!!!",

        "Hmmmm... I heard someone is saying interesting.. Morning guys, what interesting thing are you talking bout?",

        "Yoo.. Rohan was sharing his experience of what all happened yesterday and he said that something interesting happened",

        "Ohhhh.. Commonnn nowww Rohan!! No more suspense just tell fast what happened",

        "Devaaa!!! You guyss nahhh!!",

        "Hmm.. so the interesting incident iss a mysterious figure appeared in my room last night… he was futuristic and ancient tooo!!",

        "Futuristic and Ancient at the same time!!! WOW",

        "Tell me more about him please",

        "Its not him.. Its her and her name is ATHENA",

        "ATHENA.. I have heard about this somewhere.. Ig she is a ancient Greece God",

        "Areyyy Bapreeyy!!! She was so good and nice but she disappeared very quickly. I hope I will see her very soon..",

        "Next time when she comes call us too",

        "Yeahh.. Sure Friend2",

        // POST LECTURE

        "Uhhh… Finally the lecture is over ahhh….I was not at all attentive in the lecture I need a nap tbh",

        "Umm.. I actually took a nap in the lecture yk",

        "Aaaila! You twoo naaa its difficult for you… You have missed very important topics ahh",

        "Hey Broo!! I am going to find the link for the GTA Fan Andreas today itself",

        "Ahh years!! As soon as u find the link for it give it to me too so we can play the GTA Fan Andreas together",

        "Sure lets go home now",

        "Yeahh!! See you bbye",

        "Byee"
    };

    // =========================
    // SPEAKERS
    // 0 = Rohan
    // 1 = Friend 1
    // 2 = Friend 2
    // =========================
    private int[] speakers =
    {
        2,
        0,
        1,
        2,
        1,
        0,
        0,
        1,
        2,
        0,
        1,
        0,
        2,
        0,

        // POST LECTURE
        0,
        1,
        2,
        1,
        0,
        1,
        0,
        1
    };

    // =========================
    // TEACHER DIALOGUES
    // =========================
    private string[] teacherDialogues =
    {
        "Good Morning Students.. Please Sit down",

        "Today we will be learning about the Malwares in our lecture. So lets start with what is a Malware",

        "Now lets understand what is malware",

        "Malware stands for Malicious Software. It is any software or program intentionally created to damage a computer, steal information, disrupt systems, or gain unauthorized access to a device or network.",

        "For example: Suppose you download a fake PDF application from an unknown website. When you install it, a hidden program starts running and steals your passwords and personal files and sends them to an attacker.",

        "That hidden malicious program is malware.",

        "Common types of Malware are:\n\n1. Virus\n2. Worm\n3. Trojan",

        "Now lets understand and learn what is a Virus",

        "What is a Virus?\n\nA computer virus is malicious software that can attach itself to legitimate files or programs and spread when those files are executed.",

        "How to Stay Safe",

        "Download software only from trusted/official sources.",

        "Don't blindly run unknown .exe files.",

        "Scan USB drives before opening files.",

        "Keep antivirus/security software updated.",

        "Keep your operating system and applications updated.",

        "Don't disable security warnings without knowing why.",

        "Okay Class… Its time for the attendance now"
    };

    // =========================
    // START
    // =========================
    private void Start()
    {
        classroomBackground = GameObject.Find("classroom_0");

        dialogueText.text = "";

        // Fade
        fadePanel.SetActive(true);

        Image fadeImage = fadePanel.GetComponent<Image>();

        if (fadeImage != null)
        {
            Color fadeColor = fadeImage.color;
            fadeColor.a = 0f;
            fadeImage.color = fadeColor;
        }

        // Rohan
        mainStanding.SetActive(true);
        mainTalking.SetActive(false);

        // Friend 2
        frd2Standing.SetActive(true);
        frd2Talking.SetActive(false);

        // Friend 1
        frd1Arriving.SetActive(false);
        frd1Standing.SetActive(false);
        frd1Talking.SetActive(false);

        // Teacher
        teacherArriving.SetActive(false);
        teacherStanding.SetActive(false);
        teacherTalking.SetActive(false);

        // Boards
        greenboard.SetActive(false);
        greenboardMalware.SetActive(false);
        greenboardExample.SetActive(false);
        greenboardVirus.SetActive(false);
        greenboardSafety.SetActive(false);

        // Corridor
        corridor.SetActive(false);

        dialogueIndex = 0;
        friend1Arrived = false;

        teacherArrived = false;
        teacherLessonStarted = false;
        teacherIndex = 0;

        postLessonStarted = false;
        isTransitioning = false;

        history.Clear();
    }

    // =========================
    // UPDATE
    // =========================
    private void Update()
    {
        // Prevent navigation during fade transition
        if (isTransitioning)
            return;

        // E KEY - FORWARD
        if (Input.GetKeyDown(KeyCode.E))
        {
            SaveSnapshot();
            ShowNextDialogue();
        }

        // Q KEY - BACKWARD
        if (Input.GetKeyDown(KeyCode.Q))
        {
            GoBack();
        }
    }

    // =========================
    // SAVE CURRENT SCENE STATE
    // =========================
    private void SaveSnapshot()
    {
        SceneSnapshot snapshot = new SceneSnapshot();

        snapshot.dialogueIndex = dialogueIndex;
        snapshot.friend1Arrived = friend1Arrived;

        snapshot.teacherArrived = teacherArrived;
        snapshot.teacherLessonStarted = teacherLessonStarted;
        snapshot.teacherIndex = teacherIndex;

        snapshot.postLessonStarted = postLessonStarted;

        snapshot.dialogueText = dialogueText.text;

        snapshot.objects = new GameObject[]
        {
            frd2Standing,
            frd2Talking,

            frd1Arriving,
            frd1Standing,
            frd1Talking,

            mainStanding,
            mainTalking,

            teacherArriving,
            teacherStanding,
            teacherTalking,

            greenboard,
            greenboardMalware,
            greenboardExample,
            greenboardVirus,
            greenboardSafety,

            corridor,
            fadePanel,
            classroomBackground
        };

        snapshot.activeStates =
            new bool[snapshot.objects.Length];

        for (int i = 0; i < snapshot.objects.Length; i++)
        {
            if (snapshot.objects[i] != null)
            {
                snapshot.activeStates[i] =
                    snapshot.objects[i].activeSelf;
            }
        }

        Image fadeImage = fadePanel.GetComponent<Image>();

        snapshot.fadeAlpha = fadeImage != null
            ? fadeImage.color.a
            : 0f;

        history.Push(snapshot);
    }

    // =========================
    // BACKWARD NAVIGATION
    // =========================
    private void GoBack()
    {
        if (history.Count == 0)
            return;

        StopAllCoroutines();

        isTransitioning = false;

        SceneSnapshot snapshot = history.Pop();

        // Restore indices and flags
        dialogueIndex = snapshot.dialogueIndex;
        friend1Arrived = snapshot.friend1Arrived;

        teacherArrived = snapshot.teacherArrived;
        teacherLessonStarted = snapshot.teacherLessonStarted;
        teacherIndex = snapshot.teacherIndex;

        postLessonStarted = snapshot.postLessonStarted;

        // Restore dialogue text
        dialogueText.text = snapshot.dialogueText;

        // Restore character, board, and background states
        for (int i = 0; i < snapshot.objects.Length; i++)
        {
            if (snapshot.objects[i] != null)
            {
                snapshot.objects[i].SetActive(
                    snapshot.activeStates[i]
                );
            }
        }

        // Restore fade transparency
        Image fadeImage = fadePanel.GetComponent<Image>();

        if (fadeImage != null)
        {
            Color color = fadeImage.color;
            color.a = snapshot.fadeAlpha;
            fadeImage.color = color;
        }
    }

    // =========================
    // MAIN DIALOGUE CONTROLLER
    // =========================
    private void ShowNextDialogue()
    {
        // FRIEND 1 ARRIVAL
        if (dialogueIndex == 2 && !friend1Arrived)
        {
            dialogueText.text = "";

            frd1Arriving.SetActive(true);

            frd1Standing.SetActive(false);
            frd1Talking.SetActive(false);

            mainStanding.SetActive(true);
            mainTalking.SetActive(false);

            frd2Standing.SetActive(true);
            frd2Talking.SetActive(false);

            friend1Arrived = true;

            return;
        }

        // FRIEND 1 FIRST DIALOGUE
        if (dialogueIndex == 2 && friend1Arrived)
        {
            frd1Arriving.SetActive(false);

            dialogueText.text = dialogues[dialogueIndex];

            SetSpeaker(speakers[dialogueIndex]);

            dialogueIndex++;

            return;
        }

        // STUDENT DIALOGUE FINISHED
        if (dialogueIndex >= 14 &&
            !teacherArrived &&
            !postLessonStarted)
        {
            StartTeacherSequence();
            return;
        }

        // POST LESSON DIALOGUE
        if (postLessonStarted)
        {
            if (dialogueIndex < dialogues.Length)
            {
                dialogueText.text = dialogues[dialogueIndex];

                SetSpeaker(speakers[dialogueIndex]);

                dialogueIndex++;

                return;
            }

            return;
        }

        // NORMAL STUDENT DIALOGUE
        if (dialogueIndex < 14)
        {
            dialogueText.text = dialogues[dialogueIndex];

            SetSpeaker(speakers[dialogueIndex]);

            dialogueIndex++;

            return;
        }

        // TEACHER SEQUENCE
        StartTeacherSequence();
    }

    // =========================
    // TEACHER SEQUENCE
    // =========================
    private void StartTeacherSequence()
    {
        // TEACHER ARRIVES
        if (!teacherArrived)
        {
            dialogueText.text = "";

            teacherArriving.SetActive(true);

            teacherStanding.SetActive(false);
            teacherTalking.SetActive(false);

            teacherArrived = true;

            return;
        }

        // TEACHER STANDS
        if (!teacherLessonStarted)
        {
            dialogueText.text = "";

            teacherArriving.SetActive(false);

            teacherStanding.SetActive(true);
            teacherTalking.SetActive(false);

            HideStudents();

            ShowBoard(greenboard);

            teacherLessonStarted = true;

            return;
        }

        // TEACHER LESSON
        if (teacherIndex < teacherDialogues.Length)
        {
            dialogueText.text = teacherDialogues[teacherIndex];

            UpdateTeacherBoard(teacherIndex);

            teacherIndex++;

            return;
        }

        // ATTENDANCE FINISHED
        if (!postLessonStarted)
        {
            isTransitioning = true;
            StartCoroutine(FadeToPostLesson());
        }
    }

    // =========================
    // FADE TO POST LESSON
    // =========================
    private IEnumerator FadeToPostLesson()
    {
        Image fadeImage = fadePanel.GetComponent<Image>();

        if (fadeImage == null)
        {
            Debug.LogError("Fade Panel is missing its Image component!");

            isTransitioning = false;

            yield break;
        }

        // FADE IN TO BLACK
        while (fadeImage.color.a < 1f)
        {
            Color color = fadeImage.color;

            color.a = Mathf.MoveTowards(
                color.a,
                1f,
                Time.deltaTime * 2f
            );

            fadeImage.color = color;

            yield return null;
        }

        // Hold black screen
        yield return new WaitForSeconds(0.5f);

        // REMOVE TEACHER
        teacherArriving.SetActive(false);
        teacherStanding.SetActive(false);
        teacherTalking.SetActive(false);

        // Hide classroom boards
        greenboard.SetActive(false);
        greenboardMalware.SetActive(false);
        greenboardExample.SetActive(false);
        greenboardVirus.SetActive(false);
        greenboardSafety.SetActive(false);

        // Hide classroom background
        if (classroomBackground != null)
        {
            classroomBackground.SetActive(false);
        }

        // SHOW CORRIDOR
        corridor.SetActive(true);

        // BRING STUDENTS BACK
        mainStanding.SetActive(true);
        mainTalking.SetActive(false);

        frd1Arriving.SetActive(false);
        frd1Standing.SetActive(true);
        frd1Talking.SetActive(false);

        frd2Standing.SetActive(true);
        frd2Talking.SetActive(false);

        dialogueText.text = "";

        postLessonStarted = true;

        // FADE OUT FROM BLACK
        while (fadeImage.color.a > 0f)
        {
            Color color = fadeImage.color;

            color.a = Mathf.MoveTowards(
                color.a,
                0f,
                Time.deltaTime * 2f
            );

            fadeImage.color = color;

            yield return null;
        }

        // FIRST POST-LECTURE DIALOGUE
        dialogueText.text = dialogues[dialogueIndex];

        SetSpeaker(speakers[dialogueIndex]);

        dialogueIndex++;

        isTransitioning = false;
    }

    // =========================
    // HIDE STUDENTS
    // =========================
    private void HideStudents()
    {
        mainStanding.SetActive(false);
        mainTalking.SetActive(false);

        frd1Arriving.SetActive(false);
        frd1Standing.SetActive(false);
        frd1Talking.SetActive(false);

        frd2Standing.SetActive(false);
        frd2Talking.SetActive(false);
    }

    // =========================
    // UPDATE TEACHER BOARD
    // =========================
    private void UpdateTeacherBoard(int index)
    {
        // GOOD MORNING
        if (index == 0)
        {
            ShowBoard(greenboard);
            SetTeacherStanding();
        }

        // MALWARE INTRO
        else if (index == 1)
        {
            ShowBoard(greenboard);
            SetTeacherTalking();
        }

        // MALWARE
        else if (index == 2 || index == 3)
        {
            ShowBoard(greenboardMalware);
            SetTeacherTalking();
        }

        // MALWARE EXAMPLE
        else if (index == 4 || index == 5)
        {
            ShowBoard(greenboardExample);
            SetTeacherTalking();
        }

        // COMMON TYPES
        else if (index == 6)
        {
            ShowBoard(greenboardExample);
            SetTeacherTalking();
        }

        // VIRUS
        else if (index == 7 || index == 8)
        {
            ShowBoard(greenboardVirus);
            SetTeacherTalking();
        }

        // HOW TO STAY SAFE
        else if (index >= 9 && index <= 15)
        {
            ShowBoard(greenboardSafety);
            SetTeacherTalking();
        }

        // ATTENDANCE
        else if (index == 16)
        {
            ShowBoard(greenboard);
            SetTeacherStanding();
        }
    }

    // =========================
    // TEACHER TALKING
    // =========================
    private void SetTeacherTalking()
    {
        teacherStanding.SetActive(false);
        teacherTalking.SetActive(true);
    }

    // =========================
    // TEACHER STANDING
    // =========================
    private void SetTeacherStanding()
    {
        teacherTalking.SetActive(false);
        teacherStanding.SetActive(true);
    }

    // =========================
    // SHOW ONE BOARD
    // =========================
    private void ShowBoard(GameObject boardToShow)
    {
        greenboard.SetActive(false);
        greenboardMalware.SetActive(false);
        greenboardExample.SetActive(false);
        greenboardVirus.SetActive(false);
        greenboardSafety.SetActive(false);

        boardToShow.SetActive(true);
    }

    // =========================
    // SET STUDENT SPEAKER
    // =========================
    private void SetSpeaker(int speaker)
    {
        // Rohan
        mainStanding.SetActive(true);
        mainTalking.SetActive(false);

        // Friend 2
        frd2Standing.SetActive(true);
        frd2Talking.SetActive(false);

        // Friend 1
        if (friend1Arrived)
        {
            frd1Standing.SetActive(true);
            frd1Talking.SetActive(false);
        }
        else
        {
            frd1Standing.SetActive(false);
            frd1Talking.SetActive(false);
            frd1Arriving.SetActive(false);
        }

        // Rohan talking
        if (speaker == 0)
        {
            mainStanding.SetActive(false);
            mainTalking.SetActive(true);
        }

        // Friend 1 talking
        else if (speaker == 1)
        {
            frd1Standing.SetActive(false);
            frd1Talking.SetActive(true);
        }

        // Friend 2 talking
        else if (speaker == 2)
        {
            frd2Standing.SetActive(false);
            frd2Talking.SetActive(true);
        }
    }
}
