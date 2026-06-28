package com.zhuqingyang.course.student.model;

import jakarta.validation.constraints.Email;
import jakarta.validation.constraints.Max;
import jakarta.validation.constraints.Min;
import jakarta.validation.constraints.NotBlank;
import org.springframework.data.annotation.Id;
import org.springframework.data.mongodb.core.index.Indexed;
import org.springframework.data.mongodb.core.mapping.Document;

import java.time.LocalDate;

@Document(collection = "students")
public class Student {
    @Id
    private String id;

    @Indexed(unique = true)
    @NotBlank(message = "学号不能为空")
    private String studentNo;

    @NotBlank(message = "姓名不能为空")
    private String name;

    @NotBlank(message = "班级不能为空")
    private String className;

    @NotBlank(message = "研究方向不能为空")
    private String researchDirection;

    @Min(value = 0, message = "学分不能小于0")
    @Max(value = 100, message = "学分不能超过100")
    private Integer credits;

    @Email(message = "邮箱格式不正确")
    private String email;

    private String phone;
    private String advisor;
    private String project;
    private LocalDate joinedAt;
    private String status;

    public Student() {
        this.credits = 0;
        this.joinedAt = LocalDate.now();
        this.status = "在读";
    }

    public Student(String studentNo, String name, String className, String researchDirection, Integer credits,
                   String email, String phone, String advisor, String project, LocalDate joinedAt, String status) {
        this.studentNo = studentNo;
        this.name = name;
        this.className = className;
        this.researchDirection = researchDirection;
        this.credits = credits;
        this.email = email;
        this.phone = phone;
        this.advisor = advisor;
        this.project = project;
        this.joinedAt = joinedAt;
        this.status = status;
    }

    public String getId() {
        return id;
    }

    public void setId(String id) {
        this.id = id;
    }

    public String getStudentNo() {
        return studentNo;
    }

    public void setStudentNo(String studentNo) {
        this.studentNo = studentNo;
    }

    public String getName() {
        return name;
    }

    public void setName(String name) {
        this.name = name;
    }

    public String getClassName() {
        return className;
    }

    public void setClassName(String className) {
        this.className = className;
    }

    public String getResearchDirection() {
        return researchDirection;
    }

    public void setResearchDirection(String researchDirection) {
        this.researchDirection = researchDirection;
    }

    public Integer getCredits() {
        return credits;
    }

    public void setCredits(Integer credits) {
        this.credits = credits;
    }

    public String getEmail() {
        return email;
    }

    public void setEmail(String email) {
        this.email = email;
    }

    public String getPhone() {
        return phone;
    }

    public void setPhone(String phone) {
        this.phone = phone;
    }

    public String getAdvisor() {
        return advisor;
    }

    public void setAdvisor(String advisor) {
        this.advisor = advisor;
    }

    public String getProject() {
        return project;
    }

    public void setProject(String project) {
        this.project = project;
    }

    public LocalDate getJoinedAt() {
        return joinedAt;
    }

    public void setJoinedAt(LocalDate joinedAt) {
        this.joinedAt = joinedAt;
    }

    public String getStatus() {
        return status;
    }

    public void setStatus(String status) {
        this.status = status;
    }
}
